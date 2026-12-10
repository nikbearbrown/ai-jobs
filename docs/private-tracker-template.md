# Private job tracker template

See [Xiong’s public worked tracker](https://github.com/nikbearbrown/xiong-diljit-bear-brown) for the canonical example. Real seekers should keep their own trackers private.

Use a private repository per person. The root README begins with [Getting Started](getting-started.md) and then points to the indexes below. Each index links to **Markdown detail pages in that repository** for reviewed targets, shortlisted postings, and researched programs. Link to official sources from each detail page.

**Data is JSON; the pages are written from it.** Each detail page has a JSON record beside it with the same name (`organizations/companies/<slug>.json` next to `organizations/companies/<slug>.md`). The JSON holds the facts, sources, dates, statuses, decisions and picks. The Markdown page rewrites that record for a person and may add explanation, comments and charts. When they disagree, the JSON wins: correct the JSON, then rewrite the page. YAML is used only where a tool requires it, such as a GitHub Actions workflow. Keep high-volume raw feeds and old snapshots in their existing locations; index them separately rather than publishing thousands of empty cards.

| Path | Detail page must explain |
| --- | --- |
| `cv/resume.json` | Factual résumé and evidence, reviewed by the seeker, using the career evidence format. |
| `profile/profile.json` | Seeker-chosen target occupations, roles, organizations, and search preferences. |
| `gap-analysis/gaps.json` → `gap-analysis/README.md` | The JSON is the output of `python3 -m aijobs.career gap` for each target job, kept as is. The page explains each gap for a person: what the job asks for, the evidence already in the career record, what is missing, and the concrete output that would close it and how someone could check it. Move a gap to closed only when the JSON shows new confirmed evidence. |
| `organizations/companies/<slug>.md` | Company profile with activities, location evidence, and official careers route. |
| `organizations/nonprofits/<slug>.md`, `organizations/research-labs/<slug>.md`, `organizations/universities/<slug>.md`, `organizations/government/<slug>.md`, `organizations/other/<slug>.md` | The same organization fields. Use the organization’s evidenced identity; only put it in one canonical folder (see [the folder-to-MCP map](#folders-mirror-the-jobs-mcp)). Use `other` with type unknown rather than guessing. Link a lab to its parent or legal employer when known. |
| `occupations/<occupation-slug>/README.md` | Broad occupation, definition, verified SOC or other taxonomy code where available, and an index of narrower roles. |
| `occupations/<occupation-slug>/roles/<role-slug>.md` | Role definition, aliases, tasks, evidence for skill/knowledge/ability/experience/credential needs, and links to related organizations or jobs. Record mapping confidence; use `occupations/unmapped/roles/` when there is no defensible parent yet. Link plausible secondary occupations rather than duplicating the page. |
| `jobs/<posting-id>.md` | A prominent **Open the listing** link to the exact employer or official ATS detail page, exact title and hiring organization, source publisher and ID, observation date and status, location and work arrangement, stated requirements vs inferred fit, and next action. Link back to the organization and role. |
| `degrees/<award-level>/<program-slug>.md` (if in scope), e.g. `degrees/phd/` | Degree program and institution, research fit, faculty or lab, cycle, funding and deadlines as verified, and questions that remain open. Link the university in `organizations/universities/`. Keep the search that produced the pages beside them (e.g. `degrees/phd/<search-folder>/`). Keep paid predoctoral jobs and postdocs distinct from degree admissions: they are `jobs/`. |
| `applications/README.md` (private) | Application workflow and links to the application event-log contract. Keep actual histories local unless the seeker explicitly approves private sync and the audience. |

Use `organizations/README.md`, `occupations/README.md` and `degrees/README.md` as navigation. When a page moves, update internal links and leave a short forwarding page at an old bookmarked URL. When a whole top-level folder moves into this layout, list the old and new paths in the root README instead of leaving a stub folder, so the top level stays a clean mirror of the MCP.

## Folders mirror the Jobs MCP

Every folder in a tracker is a direct reflection of an entity in the [Humanitarians Jobs MCP](https://github.com/nikbearbrown/humanitarians-jobs-mcp), so whatever the MCP returns, or whatever a seeker uploads, has exactly one home. File every new upload by this table, by default and without asking, and give every folder a `README.md` that says what goes there and which MCP entity it mirrors.

| Folder | MCP entity and tools | MCP organization type or profile class filed here |
| --- | --- | --- |
| `organizations/` | organization: `organization_id`; `discover_organizations`, `get_organization`, `list_organization_facets` | The subfolder is the type. Pages hold what `get_organization` returns: activities, sites, careers route, verified H‑1B history. |
| `organizations/companies/` | organization | `for_profit`: company, company unit |
| `organizations/nonprofits/` | organization | `nonprofit`: nonprofit, nonprofit research institute that is its own legal employer |
| `organizations/research-labs/` | organization | `research_lab`: university lab, university center, university institute, any lab inside a parent employer. Link the parent. |
| `organizations/universities/` | organization | `university`: university, university school |
| `organizations/government/` | organization | `government` |
| `organizations/other/` | organization | `other`, or type unknown |
| `occupations/<occupation-slug>/` | occupation: `occupation_key` (O\*NET-SOC code) | Record the code as the MCP gives it in the README. |
| `occupations/<occupation-slug>/roles/` | role: `role_id` | Narrower kinds of work under one occupation. `occupations/unmapped/roles/` holds roles with no defensible `occupation_key` yet. |
| `degrees/<award-level>/` | degree program: `program_id`, `institution_id`, `award_level`; pathway to `occupation_key` or `role_id` | One page per program, e.g. `degrees/phd/`. |
| `jobs/` | posting: `posting_id` | The MCP does not serve postings; this skill collects them from approved boards. |

**Filing rules.**

1. If the MCP has the record, use its type and its ID or slug for the file name; don't re-decide. Otherwise decide from the organization's own evidence and record the basis on the page.
2. One canonical place per record. Other folders link to it rather than copying it.
3. A single page is `<slug>.md`. When a record gathers more than one file (an organization's H‑1B research, a program search), it becomes a folder `<slug>/` with a `README.md`.
4. Seeker-level records stay at the root: `cv/`, `profile/`, `gap-analysis/`, `applications/`. Anything about one organization, occupation, role, degree program or posting goes in that record's folder, even when it is also about the seeker (for example, the seeker's H‑1B odds through one employer go in that employer's folder).
5. Create `organizations/government/` and `organizations/other/` only when the first record needs them.

## Collection and update rules

1. Read existing records and pages and preserve manually made decisions, picks, notes, and old snapshots. Decisions and picks belong in the JSON record so the next rewrite keeps them. Use stable IDs and lowercase kebab-case filenames; do not derive job identity from title alone.
2. Resolve employer identity separately from publisher or board; link organizations and roles from posting pages. A role is a kind of work, an occupation a broader career category, and a job a specific posting. Do not claim the source assigned a SOC code when the mapping is analyst-inferred.
3. After collection, create or refresh evidence-backed pages for active shortlist records and reviewed targets. If facts are unavailable, label them unknown; if there is not enough evidence to create a useful page, record the missing evidence in the index. Don't make up a profile from a slug.
4. Require and verify an exact listing URL on every job page and make it clickable from the candidate-facing summary. A generic careers page, search URL, or third-party repost never substitutes. Preserve an unavailable exact original link on archived pages, label it unavailable, and record the check date; do not list a lead as a job if you cannot establish its exact listing URL. Record official URL, observation date and source locator per claim or grouped set of claims. Keep last observed separate from confirmed current status. A vanished or failed board refresh is not proof of closure. Historical H‑1B evidence is not a promise about a posting. Keep restricted source text, résumés, credentials, application emails and actual application outcomes out of the shared toolkit.
5. Check that navigation and relative links work, no private records from another seeker were copied, and hand-written notes survived. Opt-in private sync only after checking the destination and audience.

[Application event-log documentation](application-history.md).
