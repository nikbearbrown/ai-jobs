# Personal job search: optional Jobs MCP companion

See [Xiong’s real-employer demonstration](https://github.com/nikbearbrown/xiong-diljit-bear-brown) for the canonical public example. The applicant and portfolio are fictional.

The [Jobs MCP](https://github.com/nikbearbrown/humanitarians-jobs-mcp) is designed to help discover jobs and employers. This toolkit is for the searches people want to keep running themselves. The MCP is not required, and neither the collector nor the digest calls an AI model. Use Claude Code, Codex, or a similar assistant to help set it up, check evidence, and refine the watchlist.

Start with [Getting Started](getting-started.md): review your résumé JSON, create your search profile, and work through a first target gap. Use this guide once you want to collect exact postings.

## From discovery to collection

1. Start with a question such as “Which nonprofits and startups around Boston have data engineering roles?” Use only tools actually present in the MCP. Its first prototype is posting search, facets, and one-posting lookup. Structured employer discovery (including employer type) and filing evidence are planned, not live guarantees. Use a manual employer shortlist until then.
2. Keep approved discoveries as [lead records](examples/lead.json) in your private repository, with the MCP snapshot, source URL and check date. Company type, mission, specialties, locations and role families can guide which boards you watch and which titles you prioritize. A company lead, a matched board and an exact open posting are three different things.
3. For visa history, prefer [DOL foreign labor disclosure data](https://www.dol.gov/agencies/eta/foreign-labor/performance). Match employer/legal entity, role family or duties, and where useful worksite, filing period, and wage. Preserve the filing case ID, source, coverage period and reasons for the match. A filing is historical evidence, not proof of issuance, hiring, present sponsorship, or individual eligibility. “No record found” may be incomplete coverage. A current posting's sponsorship wording, if any, goes in a separate field. The first link on each posting card goes directly to that exact employer or ATS listing. A redirect to a generic careers page does not verify the exact job; retain the original URL only as an archival reference and label its status. Never silently use visa history as a hard exclusion.
4. Link each approved board from the employer's own site and use supported public endpoints where collection is allowed. Copy [watchlist.json](examples/watchlist.json) to the profile, replace the fictional record, and approve only the boards you want to monitor. The initial personal adapters are Greenhouse, Lever and Ashby. Use manual review for sites without a supported permitted source. Never bypass sign-in, anti-bot controls, or a rate limit.
5. Collect before filtering. Keep dated unfiltered, normalized posting facts in your private repo, with source IDs and timestamps, then use title terms for the digest and shortlist. “Raw” here means the facts before filtering, not copied employer pages, full job descriptions, credentials, recruiter details or restricted data.

## Run it

Clone this toolkit and create a **separate private GitHub repo** for your own search. Clone that repo too. Add and commit the reviewed `watchlist.json`; keep credentials outside Git. Run from the toolkit checkout with Python 3 and, for `--push`, authenticated `gh` and Git. Set Git commit identity as appropriate.

```bash
python3 -m aijobs.personal /absolute/path/to/my-private-search
python3 -m aijobs.personal /absolute/path/to/my-private-search --push
python3 -m aijobs.personal /absolute/path/to/my-private-search --push --notify slack
```

The first command writes locally and prints a preview, with neither push nor notification. For a local trial before automatic pushing, use a separate disposable profile or review and commit its generated data yourself first; the push option deliberately rejects a dirty or divergent checkout. It checks the push remote's privacy, stages only generated `data/`, and never pushes to the toolkit. A deploy key or account used by a scheduled runner should be limited to the one private repo. Local success proves collection, not delivery.

Each run writes `data/runs/<UTC timestamp>/` (postings, board outcomes, summary and new matches) plus `data/current.jsonl`. An initial baseline is not a day's new matches. A removed posting means the board no longer listed it, not a confirmed hire or closing. A failed board preserves prior observations; the digest shows board coverage. If all boards fail, the run exits without publishing a misleading “zero jobs” result.

## Optional daily digest

Choose **one** destination per scheduled run. Only date, board coverage and counts leave the private repo; no saved profile, job links, or visa details go to chat/email. Keep tokens in the runner's secret store or outside the repo in an owner-readable environment file.

| Channel | Required secrets or settings |
| --- | --- |
| Slack | `AIJOBS_SLACK_WEBHOOK` (incoming webhook for a channel you control) |
| Discord | `AIJOBS_DISCORD_WEBHOOK` (webhook for a channel you control) |
| Email | `AIJOBS_SMTP_HOST`, optional `AIJOBS_SMTP_PORT` (default 465), and `AIJOBS_SMTP_USER`, `AIJOBS_SMTP_PASSWORD`, `AIJOBS_SMTP_FROM`, `AIJOBS_SMTP_TO` for an approved SMTP-over-TLS account |

On an always-on machine, run the same command using your scheduler (cron, launchd or systemd), with absolute paths and a single non-overlapping run. For example, configure a private executable launcher that sets the required environment, changes to the toolkit checkout, and invokes the above command. Then add a cron entry like `15 8 * * * /absolute/path/to/private-launcher` (8:15 in the scheduler's timezone). Run the launcher manually once and confirm the post or email, then enable the schedule. If push fails, no digest is sent; if delivery is uncertain, inspect the destination before retrying. Disable the scheduler to stop. No schedule or webhook is enabled by this repository.

## Why this shape

Existing personal trackers informed the structure: a configurable employer/board list, dated snapshots, separation of research roles from general jobs, and a distinct role-specific filing audit. The toolkit contains only a fictional example, not private search targets, results, or personal profiles from anyone's tracker.
