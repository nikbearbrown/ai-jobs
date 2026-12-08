---
name: personal-job-search
description: Turn employer leads from Jobs MCP or a manual list into a personal job-board watchlist, collect dated postings into a private repository, and preview or deliver a daily digest.
---

# Personal job search

1. Ask for target roles, employer types (startup, established, nonprofit), location and work preferences. If Jobs MCP is available, call its advertised tools for candidate postings; use employer-discovery or evidence tools only if the server actually advertises them. Otherwise start from a user-provided list.
2. Save candidate context separately from the watchlist. Keep source links, evidence date, why the company fits, employer identity and uncertainty. Historical H-1B filings are a lead. Verify the legal employer and occupation or duties; record role mismatch, missing quarter coverage, or unknown explicitly. Treat an exact posting's current statements and availability as separate facts. See [the handoff](../../docs/personal-job-search.md).
3. Review each candidate board against the employer's own careers page. Build a `watchlist.json` from [this example](../../docs/examples/watchlist.json); mark a board approved only after the user agrees and collection is permitted. Never let a model-suggested slug activate collection. Do not work around access or rate limits.
4. Run `python3 -m aijobs.personal /path/to/profile` in the toolkit checkout. Inspect the dated raw normalized records, per-board outcomes and counts. A failed or unreadable board isn't evidence of closure. Count-only digests protect job details; the private repo holds the detail.
5. For recurring use, follow [setup](../../docs/personal-job-search.md). Use `--push` only for the user's verified private GitHub repo. Never push a personal profile to the shared toolkit. `--notify` must be opted into with a user-approved destination. Preview locally first. Do not create accounts, apply, contact employers, or place personal data or credentials in shared output.
