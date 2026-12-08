"""Validate a local career evidence record and compare it with public job requirements."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit

KINDS = {"knowledge", "skill", "ability", "experience", "education", "credential"}
BASES = {"cv", "owner_attestation", "project_artifact", "issuer_record", "third_party"}
LEVELS = {"required", "preferred", "not_specified"}
SCOPES = {"posting_stated", "company_pattern", "occupation_context", "inferred"}
REVIEW = {"pending", "confirmed", "rejected"}


def string(obj, field):
    value = obj.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError("missing or invalid " + field)
    return value


def rows(obj, field, minimum=1):
    value = obj.get(field)
    if not isinstance(value, list) or len(value) < minimum or not all(isinstance(r, dict) for r in value):
        raise ValueError("invalid " + field)
    return value


def index(records):
    result = {}
    for rec in records:
        key = string(rec, "id")
        if key in result:
            raise ValueError("duplicate record id")
        result[key] = rec
    return result


def choice(obj, field, options):
    value = string(obj, field)
    if value not in options:
        raise ValueError("unsupported " + field)


def months(obj, field):
    n = obj.get(field)
    if n is not None and (type(n) is not int or n < 0):
        raise ValueError("invalid " + field)
    return n


def position_key(r):
    return string(r, "key").strip().casefold()


def version(obj):
    if not isinstance(obj, dict) or type(obj.get("schema_version")) is not int or obj["schema_version"] != 1:
        raise ValueError("expected schema_version 1")


def validate(profile):
    version(profile)
    sources = index(rows(profile, "sources"))
    for source in sources.values():
        choice(source, "basis", BASES)
        string(source, "reference")
    claims = index(rows(profile, "claims", 0))
    for c in claims.values():
        choice(c, "kind", KINDS)
        choice(c, "review", REVIEW)
        position_key(c)
        string(c, "fact")
        if months(c, "documented_months") is not None and c["kind"] != "experience":
            raise ValueError("documented_months is only supported for experience")
        for e in rows(c, "evidence"):
            if string(e, "source_id") not in sources:
                raise ValueError("unresolved evidence source_id")
            string(e, "locator")
    return claims


def requirements(data):
    version(data)
    url = urlsplit(string(data, "source_url"))
    if url.scheme != "https" or not url.hostname or url.username or url.password:
        raise ValueError("requirements need a public HTTPS source_url")
    string(data, "checked_at")
    entries = index(rows(data, "requirements", 0))
    for r in entries.values():
        choice(r, "kind", KINDS)
        choice(r, "level", LEVELS)
        choice(r, "scope", SCOPES)
        position_key(r)
        string(r, "text")
        string(r, "locator")
        if months(r, "min_months") is not None and r["kind"] != "experience":
            raise ValueError("min_months is only supported for experience")
        if "alternatives" in r:
            raise ValueError("review alternative requirements manually before comparison")
    return entries


def compare(profile, job):
    claims = validate(profile)
    reqs = requirements(job)
    results = []
    for r in reqs.values():
        candidates = [c for c in claims.values() if c["kind"] == r["kind"] and
                      position_key(c) == position_key(r) and c["review"] != "rejected"]
        confirmed = [c for c in candidates if c["review"] == "confirmed"]
        minimum = r.get("min_months")
        qualified = [c for c in confirmed if minimum is None or
                     (c.get("documented_months") is not None and c["documented_months"] >= minimum)]
        if r["scope"] != "posting_stated":
            state = "context_only"
        elif qualified:
            state = "documented_match"
        elif confirmed:
            state = "needs_duration_evidence"
        elif candidates:
            state = "unreviewed_evidence"
        else:
            state = "not_documented"
        results.append({"id": r["id"], "requirement": r["text"], "level": r["level"], "scope": r["scope"],
                        "locator": r["locator"], "status": state,
                        "claim_ids": [c["id"] for c in (qualified if state == "documented_match" else candidates)]})
    return {"source_url": job["source_url"], "checked_at": job["checked_at"], "results": results,
            "note": "Exact reviewed mappings only. Not documented does not mean absent. No hiring or eligibility prediction."}


def select(profile, job):
    report = compare(profile, job)
    claims = validate(profile)
    ids = list(dict.fromkeys(
        c for r in sorted(report["results"], key=lambda r: r["level"] != "required")
        if r["status"] == "documented_match" for c in r["claim_ids"]))
    return {"facts": [claims[i] for i in ids], "target": report["source_url"],
            "note": "Selected source facts only. Owner reviews any rewritten résumé."}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    for mode in ("validate", "gap", "select"):
        p = sub.add_parser(mode)
        p.add_argument("profile", type=Path)
        if mode != "validate":
            p.add_argument("requirements", type=Path)
    args = parser.parse_args(argv)
    try:
        profile = read(args.profile)
        if args.mode == "validate":
            out = {"valid": True, "claims": len(validate(profile))}
        else:
            out = (compare if args.mode == "gap" else select)(profile, read(args.requirements))
    except (OSError, ValueError, TypeError) as e:
        parser.exit(2, f"Career record check failed: {e}\n")
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
