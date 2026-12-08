"""Opt-in personal collector. Never writes to the shared ai-jobs checkout."""
import argparse
import datetime as dt
from email.message import EmailMessage
import json
import os
from pathlib import Path
import re
import smtplib
import ssl
import subprocess
from urllib.parse import urlsplit
import urllib.request

from . import providers as P
from .collect import merge_state
from .http import get_json

ADAPTERS = {"greenhouse": P.gh_url, "lever": P.lv_url, "ashby": P.ab_url}
SLUG = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,119}")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")


def https(url):
    if not isinstance(url, str):
        return False
    try:
        p = urlsplit(url)
        return p.scheme == "https" and bool(p.hostname) and not (p.username or p.password)
    except ValueError:
        return False


def read_json(p):
    return json.loads(p.read_text(encoding="utf-8"))


def dump(p, data, lines=False):
    p.parent.mkdir(parents=True, exist_ok=True)
    data = ("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in data) if lines
            else json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(data, encoding="utf-8")
    tmp.replace(p)


def load_boards(config):
    boards, seen = [], set()
    for b in config["boards"]:
        if b.get("approved") is not True:
            continue
        cid, prov, slug = b["company_id"], b["provider"], b["slug"]
        if prov not in ADAPTERS or not all(SLUG.fullmatch(x) for x in (cid, slug)):
            raise ValueError("Unsupported provider or invalid company/board ID")
        if not https(b["evidence_url"]) or not b["company"].strip():
            raise ValueError("Approved boards need an employer name and HTTPS evidence URL")
        if (prov, slug) in seen:
            raise ValueError("Duplicate provider and board")
        seen.add((prov, slug))
        boards.append((cid, b["company"], prov, slug, b["evidence_url"]))
    if not 1 <= len(boards) <= 50:
        raise ValueError("Approve between 1 and 50 boards")
    return boards


def fetch(board, date, now, get=get_json):
    cid, name, prov, slug, evidence = board
    source = ADAPTERS[prov](slug)
    status, payload = get(source, timeout=25, retries=1)
    if status != 200:
        return board, False, [], source
    jobs = payload if prov == "lever" else payload.get("jobs") if isinstance(payload, dict) else None
    if not isinstance(jobs, list):
        return board, False, [], source
    records = []
    try:
        seen = set()
        for r in P.normalise(prov, payload, slug, source):
            sid = r["source_id"]
            if (sid in seen or sid in ("None", "") or not r["title"].strip() or not https(r["url"])):
                return board, False, [], source
            seen.add(sid)
            records.append({"id": f"{prov}:{slug}:{sid}", "source_id": sid, "provider": prov,
                            "board": slug, "company_id": cid, "company": name,
                            "title": r["title"], "url": r["url"], "locations": r["locations"],
                            "workplace": r["workplace"], "posted_at": r["posted_at"],
                            "first_seen": date, "last_seen": date, "status": "open",
                            "provenance": {"source_url": source, "board_evidence_url": evidence,
                                           "collected_at": now}})
    except (AttributeError, KeyError, TypeError, ValueError, OverflowError):
        return board, False, [], source
    return board, True, records, source


def collect(root, now, get=get_json):
    config = read_json(root / "watchlist.json")
    boards = load_boards(config)
    date = now.date().isoformat()
    state = root / "data/current.jsonl"
    prev = {x["id"]: x for x in map(json.loads, state.read_text(encoding="utf-8").splitlines())} if state.exists() else {}
    results = [fetch(b, date, now.isoformat(), get) for b in boards]
    rows, new, gone, statuses = merge_state(prev, results, date)
    n_read = sum(x["read_ok"] for x in statuses)
    scopes = {(b[2], b[3]) for b in boards}
    new = set(new)
    terms = config.get("title_contains", [])
    if not isinstance(terms, list) or any(not isinstance(t, str) or not t.strip() for t in terms):
        raise ValueError("title_contains must be a list of nonempty strings")
    matches = [r for r in rows if r["id"] in new and
               (not terms or any(t.casefold() in r["title"].casefold() for t in terms))]
    initial = not state.exists()
    digest = {"date": date, "boards_read": n_read, "boards_requested": len(boards),
              "open": sum(r["status"] == "open" and (r["provider"], r["board"]) in scopes for r in rows),
              "new": len(new), "missing_from_board": len(gone), "new_matches": len(matches),
              "baseline": initial}
    if not n_read:
        raise ValueError("No boards read successfully; previous state and digest left intact")
    folder = root / "data/runs" / now.strftime("%Y-%m-%dT%H%M%S%fZ")
    dump(folder / "postings.jsonl", [r for _, ok, recs, _ in results if ok for r in recs], lines=True)
    dump(folder / "boards.json", statuses)
    dump(folder / "summary.json", digest)
    dump(folder / "new-matches.jsonl", matches, lines=True)
    dump(state, rows, lines=True)
    (root / "data/latest-run.txt").write_text(folder.relative_to(root).as_posix() + "\n", encoding="utf-8")
    return digest


def preview(d):
    t = f"Personal job search | {d['date']}: {d['boards_read']}/{d['boards_requested']} boards read."
    if d["baseline"]:
        return t + f" Baseline: {d['open']} postings recorded."
    return t + f" {d['new_matches']} new matches of {d['new']} new postings; {d['missing_from_board']} no longer on a board."


def deliver(channel, message, env=os.environ):
    if channel == "email":
        msg = EmailMessage()
        msg["Subject"] = "Personal job search digest"
        msg["From"], msg["To"] = env["AIJOBS_SMTP_FROM"], env["AIJOBS_SMTP_TO"]
        msg.set_content(message)
        with smtplib.SMTP_SSL(env["AIJOBS_SMTP_HOST"], int(env.get("AIJOBS_SMTP_PORT", "465")),
                              timeout=20, context=ssl.create_default_context()) as smtp:
            smtp.login(env["AIJOBS_SMTP_USER"], env["AIJOBS_SMTP_PASSWORD"])
            if smtp.send_message(msg):
                raise ValueError("Email recipient was rejected")
        return
    url = env["AIJOBS_" + channel.upper() + "_WEBHOOK"]
    p = urlsplit(url)
    hosts = {"slack": "hooks.slack.com", "discord": "discord.com"}
    prefixes = {"slack": "/services/", "discord": "/api/webhooks/"}
    if not https(url) or p.netloc != hosts[channel] or not p.path.startswith(prefixes[channel]):
        raise ValueError("Invalid webhook destination")
    data = ({"text": message, "unfurl_links": False, "unfurl_media": False} if channel == "slack"
            else {"content": message, "allowed_mentions": {"parse": []}})
    request = urllib.request.Request(url, method="POST", data=json.dumps(data).encode(),
                                     headers={"Content-Type": "application/json"})
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *args, **kwargs):
            return None
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=20) as response:
        body = response.read(8).strip()
        if (channel == "slack" and (response.status != 200 or body != b"ok")) or (
                channel == "discord" and response.status not in (200, 204)):
            raise ValueError("Digest rejected")


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def verified_private(root):
    url = git(root, "remote", "get-url", "--push", "origin")
    m = re.fullmatch(r"(?:https://github\.com/|git@github\.com:)(.+?)(?:\.git)?", url)
    if not m or not REPO.fullmatch(m[1]):
        raise ValueError("Origin must point to a GitHub repository")
    top = Path(git(root, "rev-parse", "--show-toplevel")).resolve()
    if root != top or m[1].split("/")[-1].lower() in {"ai-jobs", "humanitarians-jobs-mcp"}:
        raise ValueError("Use the root of your own separate repository")
    result = subprocess.check_output(
        ["gh", "repo", "view", m[1], "--json", "visibility,nameWithOwner"], text=True)
    record = json.loads(result)
    if record["visibility"] != "PRIVATE" or record["nameWithOwner"].lower() != m[1].lower():
        raise ValueError("Origin is not confirmed private")
    return m[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile_dir", type=Path)
    parser.add_argument("--push", action="store_true", help="Commit collection data and push to verified private origin")
    parser.add_argument("--notify", choices=["slack", "discord", "email"], help="Explicitly send the count-only digest")
    args = parser.parse_args()
    root = args.profile_dir.resolve()
    if root == Path(__file__).resolve().parent.parent:
        parser.error("use a separate profile directory")
    if args.push:
        verified_private(root)
        if git(root, "status", "--porcelain"):
            parser.error("private checkout must be clean; commit your reviewed config first")
        branch = git(root, "symbolic-ref", "--short", "HEAD")
        if git(root, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}") != "origin/" + branch:
            parser.error("current branch must track the same branch name on origin")
        git(root, "fetch", "--quiet", "origin")
        if git(root, "rev-parse", "HEAD") != git(root, "rev-parse", "@{u}"):
            parser.error("sync the private branch before collecting")
    result = collect(root, dt.datetime.now(dt.timezone.utc))
    digest = preview(result)
    print(digest)
    if args.push:
        git(root, "add", "--", "data")
        git(root, "commit", "-m", "Update personal job collection " + result["date"])
        verified_private(root)
        git(root, "push", "origin", f"HEAD:refs/heads/{branch}")
    if args.notify:
        try:
            deliver(args.notify, digest)
        except Exception as e:
            parser.exit(1, f"Digest send failed or unconfirmed ({type(e).__name__}); do not retry blindly.\n")


if __name__ == "__main__":
    main()
