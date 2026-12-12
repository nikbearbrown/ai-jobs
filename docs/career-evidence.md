# Career evidence and job gap analysis

Start with [Xiong’s runnable résumé and gap-analysis example](examples/xiong/README.md). The smaller fixtures below are for testing the file format.

Use [cv-to-json](../skills/cv-to-json/SKILL.md) in your own Claude Code or Codex workspace. The assistant reads your selected résumé or CV and drafts JSON; you confirm the claims. The Python helper validates and compares the resulting JSON. It doesn't parse PDF/DOCX itself, call a model, access the network, or decide whether you are qualified.

Your **private career record** is the source of truth for derived résumés. Preserve career history once, with evidence and exact wording where it matters. A tailored résumé is a view of those facts, not a new source of facts. Refresh the master by attaching evidence or correcting a fact with your review. Only share a derived résumé you approve.

## Where each record lives

- `cv/resume.json` is factual history and evidence. The legacy example filename “career-profile” refers to this record, not to your search preferences.
- `profile/profile.json` is what you want to target: occupations, roles, organizations and preferences. Do not feed it to `aijobs.career` as evidence.
- `gap-analysis/` holds comparisons. A role baseline is not the same as an exact posting; do not label an occupational baseline as a posting requirement just to get a match.

## Two separate inputs for a posting comparison

- [Career record example](examples/career-profile.json): structured history and granular evidence claims for knowledge, skills, abilities, experience, education and credentials. Claims have stable IDs, a type, a canonical key, a factual statement, review status and one or more evidence locators. Record the role/project, organization, and dates with their original precision when given. Use null or omit unknown dates; don't invent them. `sources` stores the source type and reference. A résumé or owner statement is not independent proof; issuer records, artifact evidence and others' verification should stay distinguishable. Don't copy contact information, protected personal details, or confidential source documents into the record by default.
- [Job requirement example](examples/job-requirements.json): the job source and check date, requirement type, stated text or permitted summary, source locator, normalized key, and required/preferred/not specified. Company patterns and occupational baselines are context rather than advertised requirements. Keep employer-wide demand, exact openings and inferences separate. Store `min_months` only when explicitly stated; use `documented_months` only for reviewed, role-specific evidence. Never add overlapping months or use a single skill mention as evidence of years. Nontrivial alternatives (“degree **or** equivalent experience”) and transferable skills need human review, not binary matching.

```bash
python3 -m aijobs.career validate docs/examples/career-profile.json
python3 -m aijobs.career gap docs/examples/career-profile.json docs/examples/job-requirements.json
python3 -m aijobs.career select docs/examples/career-profile.json docs/examples/job-requirements.json
```

The gap report distinguishes a documented match, evidence needing review, duration needing evidence, a requirement not documented in the profile, and context-only signals. The last is never counted as an applicant gap. Rank required items before preferred ones; for every important shortfall ask first whether the person has evidence not yet captured. Otherwise suggest a concrete learning or portfolio step with a way to demonstrate the missing capability. Exact keys are a conservative first pass: review synonyms, equivalence, dates, level and false matches rather than inventing a fit score. `select` returns matched, confirmed facts for the assistant to rearrange and reword.

It is fine to keep the master JSON local only. If you choose to store it in a repository, use your own private repo and don't place it under the collector's auto-staged `data/` tree. The public Jobs MCP should receive job/occupation queries, never your CV, history JSON, or personal gap report.
