---
name: personal-job-search
description: Get started with a reviewed résumé JSON, conversational job-search profile, and private gap analysis; then discover organizations and roles, collect approved public job postings, and optionally preview a daily digest.
---

# Personal job search

## Getting started (default for a new seeker)

Follow [Getting Started](../../docs/getting-started.md). Check the authorized workspace for the two records first, and resume at the first incomplete step. Do not ask someone who already has both records to start over.

1. With a supplied résumé, draft `cv/resume.json` using [cv-to-json](../cv-to-json/SKILL.md). If no résumé is supplied, offer to take work and education history conversationally. Save factual history only. Show pending claims and uncertainties for the seeker's review, and only confirm claims the seeker actually approves. A successful syntax check is not factual confirmation.
2. Create `profile/profile.json` from the [blank template](../../docs/examples/search-profile.json) or safely update the existing profile. Let the seeker add, remove, or reprioritize occupations, roles, and target organizations by talking. Accept only their stated choices; separate suggestions, organization kinds, and search constraints. Preserve existing keys and choices. Do not infer geography, visa status, seniority preferences, or target commitments from the CV.
3. When the seeker has reviewed the résumé and chosen a target, start a local `gap-analysis/` report. Use the [career evidence workflow](../../docs/career-evidence.md); prefer a checked posting when available or clearly label a sourced role baseline as exploratory. Separate documented match, unreviewed or transferable evidence, and **not documented**. Prioritize required gaps before preferences and give a concrete action and evidence to produce. Keep the résumé, profile and report local unless the seeker opts into verified private sync.

## After onboarding: discover and collect

1. Use only advertised Jobs MCP tools for vetted occupation, role, organization and course context, and pass only the public search criteria needed. Find actual postings separately on approved boards. If Jobs MCP is unavailable, start from the user's targets or official employer sources.
2. Save candidate context separately from the watchlist. Keep source links, evidence date, why the company fits, employer identity and uncertainty. Historical H-1B filings are a lead. Verify the legal employer and occupation or duties; record role mismatch, missing quarter coverage, or unknown explicitly. Treat an exact posting's current statements and availability as separate facts. See [the handoff](../../docs/personal-job-search.md).
3. Review each candidate board against the employer's own careers page. Build a `watchlist.json` from [this example](../../docs/examples/watchlist.json); mark a board approved only after the user agrees and collection is permitted. Never let a model-suggested slug activate collection. Do not work around access or rate limits.
4. Run `python3 -m aijobs.personal /path/to/profile` in the toolkit checkout. Inspect the dated raw normalized records, per-board outcomes and counts. A failed or unreadable board isn't evidence of closure. Use the [private tracker template](../../docs/private-tracker-template.md): create or refresh local GitHub Markdown detail pages for the active shortlist and reviewed organizations and roles, and PhD programs when in scope. Link the index to the local pages, then link the primary sources from the pages. Keep generated feeds, manually edited picks and historical observations intact. Preview and validate links before pushing. Do not turn a slug into an unsupported profile. Count-only digests protect job details.
5. For recurring use, follow [setup](../../docs/personal-job-search.md). Use `--push` only for the user's verified private GitHub repo. Never push a personal profile to the shared toolkit. `--notify` must be opted into with a user-approved destination. Preview locally first. A saved job is not an application. Use the [local application event log](../../docs/application-history.md) only to record user-confirmed submissions and outcomes; never infer a rejection from silence. Do not create accounts, apply, contact employers, or place personal data or credentials in shared output.
