# Private job tracker template

See [Xiong’s public worked tracker](https://github.com/nikbearbrown/xiong-diljit-bear-brown) for the canonical example. Real seekers should keep their own trackers private.

Use a private repository per person. The root README begins with [Getting Started](getting-started.md) and then points to the indexes below. Each index links to **Markdown detail pages in that repository** for reviewed targets, shortlisted postings, and researched programs. Link to official sources from each detail page. Keep high-volume raw feeds and old snapshots in their existing locations; index them separately rather than publishing thousands of empty cards.

| Path | Detail page must explain |
| --- | --- |
| `cv/resume.json` | Factual résumé and evidence, reviewed by the seeker, using the career evidence format. |
| `profile/profile.json` | Seeker-chosen target occupations, roles, organizations, and search preferences. |
| `gap-analysis/` | Private, source-grounded gap reports and next steps. |
| `organizations/companies/<slug>.md` | Company profile with activities, location evidence, and official careers route. |
| `organizations/nonprofits/<slug>.md`, `organizations/labs/<slug>.md`, `organizations/universities/<slug>.md`, `organizations/government/<slug>.md`, `organizations/other/<slug>.md` | The same organization fields. Use the organization’s evidenced identity; only put it in one canonical folder. Use `other` with type unknown rather than guessing. Link a lab to its parent or legal employer when known. |
| `occupations/<occupation-slug>/README.md` | Broad occupation, definition, verified SOC or other taxonomy code where available, and an index of narrower roles. |
| `occupations/<occupation-slug>/roles/<role-slug>.md` | Role definition, aliases, tasks, evidence for skill/knowledge/ability/experience/credential needs, and links to related organizations or jobs. Record mapping confidence; use `occupations/unmapped/roles/` when there is no defensible parent yet. Link plausible secondary occupations rather than duplicating the page. |
| `jobs/<posting-id>.md` | A prominent **Open the listing** link to the exact employer or official ATS detail page, exact title and hiring organization, source publisher and ID, observation date and status, location and work arrangement, stated requirements vs inferred fit, and next action. Link back to the organization and role. |
| `phd/<program-slug>.md` (if in scope) | Degree, research fit, faculty or lab, cycle, funding and deadlines as verified, and questions that remain open. Keep paid predoctoral jobs and postdocs distinct from degree admissions. |
| `applications/README.md` (private) | Application workflow and links to the application event-log contract. Keep actual histories local unless the seeker explicitly approves private sync and the audience. |

Use `organizations/README.md` and `occupations/README.md` as navigation. When a page moves, update internal links and leave a short forwarding page at an old bookmarked URL.

## Collection and update rules

1. Read existing pages and preserve manually edited decisions, picks, notes, and old snapshots. Use stable IDs and lowercase kebab-case filenames; do not derive job identity from title alone.
2. Resolve employer identity separately from publisher or board; link organizations and roles from posting pages. A role is a kind of work, an occupation a broader career category, and a job a specific posting. Do not claim the source assigned a SOC code when the mapping is analyst-inferred.
3. After collection, create or refresh evidence-backed pages for active shortlist records and reviewed targets. If facts are unavailable, label them unknown; if there is not enough evidence to create a useful page, record the missing evidence in the index. Don't make up a profile from a slug.
4. Require and verify an exact listing URL on every job page and make it clickable from the candidate-facing summary. A generic careers page, search URL, or third-party repost never substitutes. Preserve an unavailable exact original link on archived pages, label it unavailable, and record the check date; do not list a lead as a job if you cannot establish its exact listing URL. Record official URL, observation date and source locator per claim or grouped set of claims. Keep last observed separate from confirmed current status. A vanished or failed board refresh is not proof of closure. Historical H‑1B evidence is not a promise about a posting. Keep restricted source text, résumés, credentials, application emails and actual application outcomes out of the shared toolkit.
5. Check that navigation and relative links work, no private records from another seeker were copied, and hand-written notes survived. Opt-in private sync only after checking the destination and audience.

[Application event-log documentation](application-history.md).
