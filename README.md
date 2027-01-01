# ai-jobs

## Current collection statistics

<!-- collection-stats:start -->
**Latest completed collection: 2027-01-01 (UTC).**
Historical summary coverage begins 2026-10-24; dates may have gaps.

| Measure | Count |
|---|---:|
| Posting identities tracked over time | 235,730 |
| Open in cumulative state | 83,285 |
| Previously seen, now marked gone | 152,445 |
| New identities this run | 1,767 |
| Marked gone this run | 1,861 |
| Employer boards requested | 698 |
| Boards read successfully | 697 |
| Boards that failed | 1 |
| Company catalog entries | 2,574 |
| Job-title catalog entries | 1,609 |
| Title families | 27 |
| Dated collection summaries | 69 |

### Open postings by source

| Category | Count |
|---|---:|
| greenhouse | 36,054 |
| smartrecruiters | 33,214 |
| ashby | 10,156 |
| lever | 3,692 |
| recruitee | 134 |
| workable | 35 |

### Open postings by title family

| Category | Count |
|---|---:|
| (no SEIS title family) | 60,008 |
| software-engineering | 7,059 |
| product-management | 2,840 |
| solutions-customer | 2,267 |
| cloud-devops-sre | 1,993 |
| early-career | 1,138 |
| security | 943 |
| ai-engineering | 895 |
| design-ux | 738 |
| evals-quality | 693 |
| analytics | 636 |
| research | 572 |
| robotics-cps | 489 |
| leadership | 483 |
| data-science | 480 |
| data-engineering | 439 |
| ml-engineering | 415 |
| it-enterprise | 352 |
| marketing-brand | 325 |
| devrel-education | 194 |
| gamedev-graphics | 89 |
| hpc-ai-infra | 79 |
| ai-governance-risk | 52 |
| fintech-quant | 49 |
| healthcare-ai | 27 |
| search-nlp | 11 |
| ai-training-data | 10 |
| public-sector-research | 9 |

### Open postings by title-based seniority

| Category | Count |
|---|---:|
| (not stated in title) | 52,320 |
| senior | 15,116 |
| staff | 4,678 |
| exec | 3,808 |
| director | 3,361 |
| entry | 1,527 |
| intern | 1,100 |
| mid | 777 |
| manager | 598 |

[Machine-readable current statistics](data/jobs/latest-stats.json) · [Daily summary](data/jobs/2027-01-01/summary.json) · [Board health](data/jobs/2027-01-01/boards.json) · [SEIS-fit report](data/jobs/2027-01-01/seis-fit.md).

Counts refer to provider-specific posting identities, not deduplicated vacancies or the entire job market. An unavailable board does not close its jobs; cumulative open state can therefore exceed the freshly observed subset used by SEIS-fit. Title/seniority classifications are heuristic, not verified eligibility.

The server pushes aggregate results daily. The cumulative posting-level state stays local; dated posting files are retained for about seven days. Full employer ad text is not stored.
<!-- collection-stats:end -->


## Getting started

1. **Create and check your [résumé JSON](docs/career-evidence.md)** at `cv/resume.json`. Supply a résumé or describe your history, then verify what the assistant extracted.
2. **Create your [search profile](docs/examples/search-profile.json)** at `profile/profile.json`. Talk to Claude Code or Codex to add the occupations, roles, and organizations you actually want to pursue.
3. **Start [gap analysis](docs/getting-started.md)** once the résumé is reviewed and you’ve selected a target. See what your evidence supports and what to learn or demonstrate next.

Follow the [Getting Started guide](docs/getting-started.md) or [run Xiong’s worked example](docs/examples/xiong/README.md). Collection and alerts are optional and come later. Before contacting anyone or attending an interview, use [Correspondence](skills/correspondence/SKILL.md) to check names, pronunciation, and prior contact.

## What comes from Jobs MCP, and what stays with you

[Humanitarians Jobs MCP](https://github.com/nikbearbrown/humanitarians-jobs-mcp) is an optional, read-only source of vetted, annotated job-search context. It is designed to return the relevant part of the AI Jobs Map, with sources and uncertainty, for the organizations, occupations, roles, and education pathways you ask about. Check the server repository for pilot status and coverage.

AI Jobs is the toolkit you run on your machine. Use MCP context or your own leads to check job boards, build a personal posting list, compare requirements with verified résumé evidence, and record your gaps and next steps. Your résumé JSON, saved postings, and gap analysis stay in your workspace by default. Use private sync or alerts only if you opt in. Send search criteria to the MCP, not your local files. Your assistant's provider may have its own data-handling settings.

## Use it for your own job search

This repo is the optional companion to [Humanitarians Jobs MCP](https://github.com/nikbearbrown/humanitarians-jobs-mcp). Start from MCP leads or your own list, approve public employer boards, and collect posting facts into a separate private repository. You can opt into a daily count-only Slack, Discord or email digest.

- [Personal job search guide](docs/personal-job-search.md)
- [Private tracker template and GitHub detail pages](docs/private-tracker-template.md)
- [Application history event log](docs/application-history.md)
- [Claude Code / Codex skill](skills/personal-job-search/SKILL.md)
- [Correspondence skill](skills/correspondence/SKILL.md): verify names, pronunciation, and relationship context ([standalone download](https://github.com/nikbearbrown/correspondence))
- [Convert my CV/résumé to JSON and check a job gap](docs/career-evidence.md)
- [Lessons carried over from the Reallocation Engine](docs/lessons-from-the-reallocation-engine.md)

## Executive summary

**What this is.** A collector that reads companies' public job boards and writes every posting in one shape, so a SEIS (Software Engineering & Information Systems, Northeastern) graduate can search jobs across thousands of employers instead of one careers page at a time. This repo is the first slice: the list of **job titles** a SEIS graduate gets hired into, the list of **companies** that might hire one, which of those companies have a board we can read, and a first collection from the boards that answered.

**Why.** Lectern (Professor Bear's job search) watches 18 boards for a different purpose. The seis.jobs site has only fictional sample postings. This repo is meant to be the real data behind seis.jobs, and the thing the Hetzner box can run daily.

**What was found (2026-10-24).**
* **1,609 job titles in 27 families** ([data/titles/titles.json](data/titles/titles.json)), each family tied to the SEIS courses that teach it ([data/courses.json](data/courses.json), the 22 courses on seisai.site). Entry-level forms (Junior, Associate, New Grad, I, Intern) of the titles that take them add 11,966 more search strings.
* **2,574 companies** ([data/companies/companies.csv](data/companies/companies.csv)) across 13 sectors, written from general knowledge. **719 (28%) have a confirmed readable board** on Greenhouse, Lever, Ashby, SmartRecruiters or Recruitee ([boards.csv](data/companies/boards.csv)); **1,818 (71%) have none on those systems**, because they use Workday, iCIMS, Taleo, SuccessFactors or their own site, which are not read yet. Sector coverage is in [ats-coverage.md](data/companies/ats-coverage.md).
* **First collection: 84,282 open postings from 715 distinct boards, every board read successfully** ([summary](data/jobs/2026-10-24/summary.json)). Without Domino's store postings (24,833), 41% of postings have a title in a SEIS family; **1,891 are marked entry-level or internship by title, 1,079 of them in the US** ([entry-level.csv](data/jobs/2026-10-24/entry-level.csv), [seis-fit.md](data/jobs/2026-10-24/seis-fit.md)).
* A company's mention in the 112 SEIS student stories is a pointer, not a hire count: Amazon (21), LinkedIn (20), Google (9), Microsoft (8), Nokia (7), OpenAI (6), Snowflake (6), MongoDB (6) ([seis-story-mentions.json](data/companies/seis-story-mentions.json)).

**What is NOT done or NOT true yet.**
* **Daily collection is operational.** The Hetzner daily timer runs at 04:30 UTC and the weekly board probe runs on Wednesdays. See the current statistics above and [collector plan](docs/collector-plan.md).
* **Source coverage is incomplete.** Workable is now represented in the current provider counts when its public boards respond; throttling and Retry-After remain mandatory. Coverage differs across dates.
* **The big regulated employers are mostly absent** (banks, hospitals, consultancies, government): they sit on systems with no adapter yet. Workday is the first one to build. LinkedIn, Indeed and Glassdoor are deliberately not used (their terms forbid scraping).
* **The company list is from memory.** Some names may be defunct, acquired or renamed (not checked); they would show as "no board". Existence of a name is not evidence of hiring.
* **Seniority and title family are read from the title alone**, by crude rules (`seniority-v1`, `title-ngram-v1`). Most postings carry no level word, so "entry-level" undercounts what a new graduate could apply for. Visa sponsorship, degree requirements and years of experience need the ad text, which is not read yet.
* The title list was extended once from titles seen on real boards (unmatched "Fullstack Engineer", "Deployed Engineer", "Solution Engineer" and similar); it will keep growing.

## What is in the repo

| Path | What |
|---|---|
| `schema/job.schema.json` | the canonical posting; unstated fields are `null`, our conclusions are under `inferred` with the rule that made them |
| `docs/canonical-form.md` | how each ATS maps to it (field table) and what is not covered |
| `docs/collector-plan.md` | how it runs on the Hetzner box, and how to stop or undo it |
| `ops/` | `run-daily.sh`, `run-weekly-probe.sh` and the four systemd units installed on the box |
| `docs/adding-a-category.md` | how a new category (game jobs, designer jobs, ...) reaches the box and the daily output |
| `data/courses.json` | the 22 SEIS AI courses, copied from seisai.site/courses |
| `data/titles/titles.src.txt` -> `titles.json` | the title list; edit the `.src.txt` |
| `data/companies/src/*.txt` -> `companies.csv` | the company list by segment; `Name=slug1,slug2` adds slug guesses |
| `data/probes/probe-DATE.jsonl` | which ATS each company is on, with how the board was confirmed |
| `data/companies/boards.csv`, `ats-coverage.md` | confirmed boards and the coverage report |
| `data/jobs/DATE/` | `summary.json`, `boards.json`, `seis-fit.md` (tracked); posting-level files are local, apart from the approved first-run entry-level CSV |
| `research/` | possible papers, one folder each with a `paper-draft.md`; see `research/README.md` |
| `aijobs/` | the code: Python standard library only, no keys |

## Run it

```bash
python3 -m unittest discover -s tests            # 11 tests, no network
python3 -m aijobs.build_titles                   # titles.src.txt -> titles.json
python3 -m aijobs.build_companies                # src/*.txt -> companies.csv
python3 -m aijobs.sync --no-probe                   # both of the above, plus a check that nothing is stale (the box does this every morning)
python3 -m aijobs.probe --workers 12             # find each company's board (about 30 minutes; resumable; throttled per host)
python3 -m aijobs.report data/probes/probe-DATE.jsonl
python3 -m aijobs.collect --probe data/probes/probe-DATE.jsonl     # read every confirmed board (about 3 minutes)
python3 -m aijobs.seisfit DATE                   # SEIS-fit report + entry-level.csv
python3 -m aijobs.story_mentions /path/to/books/seis
```

## Rules this repo keeps

1. **A slug match is not a company match.** A board counts as the company's only when it names itself or its ads mention the company. 37 boards were found and not confirmed (for example xAI's Greenhouse board belongs to "SpaceXSI"); they are listed for a person and not collected.
2. **A board that fails to load never closes its postings.** `gone` only when the board was read and no longer lists the id (tested in `tests/test_aijobs.py`).
3. **Ad text is hashed, not stored.** It is a copy of the company's ad.
4. **A 429 is not a 404.** An error is recorded as an error, never as "no such board".
5. The shared collector does not post or send. Personal runs only push or send when explicitly configured.
6. **Data is JSON; Markdown is written from it for people.** Every record a script, test or assistant reads is a `.json` file: postings, profiles, watchlists, leads, career records, gap reports. A Markdown page rewrites that JSON for a human reader and may add explanation, comments and charts, and HTML for people is built from the Markdown. A fact must never live only in a Markdown table. YAML is used only where a tool requires it, such as a GitHub Actions workflow. Lessons behind this rule: [docs/lessons-from-the-reallocation-engine.md](docs/lessons-from-the-reallocation-engine.md).

## Decisions waiting for Professor Bear

1. The repository is **public** (it was created private on 2026-10-24). It has **no licence file**, so reuse terms are undefined: choose a licence. `data/jobs/2026-10-24/entry-level.csv` (a list of 1,891 individual postings, committed from the first Mac run) stays in the public tree: decided 2026-11-11. A posting's company, title, location and link are facts and can be published; only the ad's own text is the employer's, and it is hashed, not stored.
2. Which adapter next: Workday (most banks, hospitals, consultancies), or USAJOBS (federal, has a documented free API)?
3. How to publish a broader rights-checked posting-level export; the shared collector currently pushes aggregate results only.
