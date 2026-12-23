---
name: personal-job-search
description: "Get started with a reviewed r\u00e9sum\u00e9 JSON, conversational job-search profile, and private gap analysis; then discover organizations and roles, collect approved public job postings, and optionally preview a daily digest. Files every upload and result in a private repo whose folders mirror the Jobs MCP: organizations (companies, nonprofits, research labs, universities), occupations with their roles, degrees such as PhD programs, and jobs."
---

# Personal job search

For a worked example, use [Xiong’s tutorial](../../docs/examples/xiong/README.md) instead of reusing anyone’s private tracker.

## Where every upload goes

A seeker's private repo mirrors the Jobs MCP's entities, so each upload or result has exactly one home. File by this table by default; do not ask where something goes. Every folder gets a `README.md` saying what goes there and which MCP entity it mirrors. Full rules: [folders mirror the Jobs MCP](../../docs/private-tracker-template.md#folders-mirror-the-jobs-mcp).

| Upload or result about | Goes in | Mirrors in the Jobs MCP |
| --- | --- | --- |
| A company, or a unit of one | `organizations/companies/<slug>.md` | organization, type `for_profit` |
| A nonprofit | `organizations/nonprofits/<slug>.md` | organization, type `nonprofit` |
| A research lab, center or institute inside a parent | `organizations/research-labs/<slug>.md`, linking the parent | organization, type `research_lab` |
| A university or one of its schools | `organizations/universities/<slug>.md` | organization, type `university` |
| A government group, or a type not yet known | `organizations/government/`, `organizations/other/` (create on first use) | organization, type `government`, `other` |
| An occupation | `occupations/<occupation-slug>/README.md` | occupation, `occupation_key` |
| A role | `occupations/<occupation-slug>/roles/<role-slug>.md`; `occupations/unmapped/roles/` if no parent yet | role, `role_id` |
| A degree program, such as a PhD, and the search behind it | `degrees/<award-level>/<program-slug>.md`; the search in `degrees/<award-level>/<search-folder>/` | degree program, `program_id`, `award_level` |
| One job posting | `jobs/<posting-id>.md` | posting, `posting_id` |
| The seeker | `cv/`, `profile/`, `gap-analysis/`, `applications/` at the root | private workspace |

When the MCP has the record, use its type and ID or slug; don't re-decide. A record that gathers several files becomes a folder `<slug>/` with a `README.md`. Anything about one organization, occupation, role, program or posting goes in that record's folder, even when it is also about the seeker. Example: a PhD applicant's tracker keeps program pages in `degrees/phd/`, the program-search agent and its dated sweeps in `degrees/phd/<search-folder>/`, the universities in `organizations/universities/`, and H‑1B research on their current employer in `organizations/companies/<employer>/h1b/`. To move an older tracker into this layout, `git mv` the files (no copies), fix the links, and list old and new paths in the root README.

## Getting started (default for a new seeker)

Follow [Getting Started](../../docs/getting-started.md). Check the authorized workspace for the two records first, and resume at the first incomplete step. Do not ask someone who already has both records to start over.

1. With a supplied résumé, draft `cv/resume.json` using [cv-to-json](../cv-to-json/SKILL.md). If no résumé is supplied, offer to take work and education history conversationally. Save factual history only. Show pending claims and uncertainties for the seeker's review, and only confirm claims the seeker actually approves. A successful syntax check is not factual confirmation.
2. Create `profile/profile.json` from the [blank template](../../docs/examples/search-profile.json) or safely update the existing profile. Let the seeker add, remove, or reprioritize occupations, roles, and target organizations by talking. Accept only their stated choices; separate suggestions, organization kinds, and search constraints. Preserve existing keys and choices. Do not infer geography, visa status, seniority preferences, or target commitments from the CV.
3. When the seeker has reviewed the résumé and chosen a target, start a local `gap-analysis/` report. Use the [career evidence workflow](../../docs/career-evidence.md); prefer a checked posting when available or clearly label a sourced role baseline as exploratory. Separate documented match, unreviewed or transferable evidence, and **not documented**. Prioritize required gaps before preferences and give a concrete action and evidence to produce. Keep the résumé, profile and report local unless the seeker opts into verified private sync.

## Correspondence and interview preparation

Before drafting messages or preparing for an interview, use [Correspondence](../correspondence/SKILL.md). Confirm the exact preferred name and spelling, offer pronunciation with an uncertainty label, recover relevant prior contact, and distinguish commitments from proposals. Provide a private briefing and a clean separate draft. Never put the briefing in shared trackers or employer-facing messages; never contact anyone without authorization.

## After onboarding: discover and collect

1. Use only advertised Jobs MCP tools for vetted occupation, role, organization and course context, and pass only the public search criteria needed. Find actual postings separately on approved boards. If Jobs MCP is unavailable, start from the user's targets or official employer sources.
2. Save candidate context separately from the watchlist. Keep source links, evidence date, why the company fits, employer identity and uncertainty. Historical H-1B filings are a lead. Verify the legal employer and occupation or duties; record role mismatch, missing quarter coverage, or unknown explicitly. Treat an exact posting's current statements and availability as separate facts. See [the handoff](../../docs/personal-job-search.md).
3. Review each candidate board against the employer's own careers page. Build a `watchlist.json` from [this example](../../docs/examples/watchlist.json); mark a board approved only after the user agrees and collection is permitted. Never let a model-suggested slug activate collection. Do not work around access or rate limits.
4. Run `python3 -m aijobs.personal /path/to/profile` in the toolkit checkout. Inspect the dated raw normalized records, per-board outcomes and counts. A failed or unreadable board isn't evidence of closure. Use the [private tracker template](../../docs/private-tracker-template.md): create or refresh a JSON record and a Markdown detail page written from it for each item on the active shortlist and each reviewed organization and role, and each degree program (such as a PhD program) when in scope, each in the folder [the layout](#where-every-upload-goes) gives it. Data is JSON; Markdown is for people. Link the index to the local pages. Every job posting page must begin with an **Open the listing** link to the exact employer or official ATS listing, then summarize the work. Verify the click-out reaches that job, not a generic careers page, search results, or third-party repost. If the exact original URL is known but now unavailable, retain it and label the record archived, not open; if no exact listing URL can be established, keep the lead out of the job-posting list. Place a direct listing link alongside a role-page evidence example when it refers to a specific job. Keep generated feeds, manually edited picks and historical observations intact. Preview and validate links before pushing. Do not turn a slug into an unsupported profile. Count-only digests protect job details.
5. For recurring use, follow [setup](../../docs/personal-job-search.md). Use `--push` only for the user's verified private GitHub repo. Never push a personal profile to the shared toolkit. `--notify` must be opted into with a user-approved destination. Preview locally first. A saved job is not an application. Use the [local application event log](../../docs/application-history.md) only to record user-confirmed submissions and outcomes; never infer a rejection from silence. Do not create accounts, apply, contact employers, or place personal data or credentials in shared output.
