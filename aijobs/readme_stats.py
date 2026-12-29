"""Generate a count-only current dataset report, from the collector's state."""
import argparse
import collections
import json
from pathlib import Path

START = "<!-- collection-stats:start -->"
END = "<!-- collection-stats:end -->"

def collect_stats(root, state, date):
    dates = sorted(root.glob("????-??-??/summary.json"))
    reports = [json.loads(p.read_text()) for p in dates if p.parent.name <= date]
    if not reports or reports[-1]["date"] != date:
        raise ValueError("Requested date has no collection summary")
    day = reports[-1]
    statuses = collections.Counter()
    ids = set()
    with state.open() as rows:
        for line in rows:
            row = json.loads(line)
            if row["id"] in ids:
                raise ValueError("Duplicate posting identity")
            ids.add(row["id"])
            statuses[row["status"]] += 1
    if statuses["open"] != day["postings_open"] or set(statuses) - {"open", "gone"}:
        raise ValueError("State does not match dated summary")
    c = day["categories"]
    out = {
        "date": date, "scope": "Tracked employer-board posting identities, not unique vacancies or all market jobs.",
        "first_summary_date": reports[0]["date"], "summary_dates": len(reports),
        "posting_identities": len(ids), "open_tracked": statuses["open"],
        "gone_tracked": statuses["gone"], "boards_requested": day["boards_requested"],
        "boards_read_ok": day["boards_read_ok"], "boards_failed": len(day["boards_failed"]),
        "reported_new_this_run": day["new_this_run"], "reported_gone_this_run": day["gone_this_run"],
        "catalog_companies": c["companies"], "catalog_titles": c["titles"], "catalog_title_families": c["families"],
        "open_by_provider": day["by_provider"], "open_by_title_family": day["by_title_family"],
        "open_by_seniority": day["by_seniority"],
        "source": f"data/jobs/{date}/summary.json",
        "retention": "Current cumulative structured state and recent dated posting records are local; public Git tracks counts, board reports and SEIS-fit aggregate reports. Employer ad text is not stored."
    }
    for field in ("open_by_provider", "open_by_title_family", "open_by_seniority"):
        if sum(out[field].values()) != out["open_tracked"]:
            raise ValueError(f"Inconsistent {field}")
    return out

def render(s):
    f = lambda x: f"{x:,}"
    d = s["date"]
    rows = [
        ("Posting identities tracked over time", s["posting_identities"]),
        ("Open in cumulative state", s["open_tracked"]),
        ("Previously seen, now marked gone", s["gone_tracked"]),
        ("New identities this run", s["reported_new_this_run"]),
        ("Marked gone this run", s["reported_gone_this_run"]),
        ("Employer boards requested", s["boards_requested"]),
        ("Boards read successfully", s["boards_read_ok"]),
        ("Boards that failed", s["boards_failed"]),
        ("Company catalog entries", s["catalog_companies"]),
        ("Job-title catalog entries", s["catalog_titles"]),
        ("Title families", s["catalog_title_families"]),
        ("Dated collection summaries", s["summary_dates"]),
    ]
    lines = [START, f"**Latest completed collection: {d} (UTC).**",
             f"Historical summary coverage begins {s['first_summary_date']}; dates may have gaps.",
             "", "| Measure | Count |", "|---|---:|"]
    lines += [f"| {k} | {f(v)} |" for k,v in rows]
    for title,field in [("Open postings by source", "open_by_provider"),
                        ("Open postings by title family", "open_by_title_family"),
                        ("Open postings by title-based seniority", "open_by_seniority")]:
        lines += ["", f"### {title}", "", "| Category | Count |", "|---|---:|"]
        lines += [f"| {k} | {f(v)} |" for k,v in sorted(s[field].items(), key=lambda x:(-x[1],x[0]))]
    lines += ["", f"[Machine-readable current statistics](data/jobs/latest-stats.json) · [Daily summary](data/jobs/{d}/summary.json) · [Board health](data/jobs/{d}/boards.json) · [SEIS-fit report](data/jobs/{d}/seis-fit.md).",
              "", "Counts refer to provider-specific posting identities, not deduplicated vacancies or the entire job market. An unavailable board does not close its jobs; cumulative open state can therefore exceed the freshly observed subset used by SEIS-fit. Title/seniority classifications are heuristic, not verified eligibility.",
              "", "The server pushes aggregate results daily. The cumulative posting-level state stays local; dated posting files are retained for about seven days. Full employer ad text is not stored.", END]
    return "\n".join(lines)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("date")
    ap.add_argument("--state", type=Path, default=Path("data/jobs/current.jsonl"))
    a = ap.parse_args()
    stats = collect_stats(Path("data/jobs"), a.state, a.date)
    readme = Path("README.md")
    old = readme.read_text()
    if old.count(START) != 1 or old.count(END) != 1:
        raise ValueError("README stats markers missing or ambiguous")
    before, rest = old.split(START, 1)
    _, after = rest.split(END, 1)
    content = before + render(stats) + after
    Path("data/jobs/latest-stats.json").write_text(json.dumps(stats, indent=2) + "\n")
    readme.write_text(content)

if __name__ == "__main__":
    main()
