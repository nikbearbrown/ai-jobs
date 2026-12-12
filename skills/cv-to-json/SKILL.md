---
name: cv-to-json
description: Convert a user-provided CV or résumé into a private, evidence-linked career record. Use when asked to extract career history, tailor a résumé, or compare documented skills with a target job.
---

# Convert my CV or résumé to JSON

Work inside the job seeker's authorized workspace. Read only the supplied CV, résumé or explicitly selected supporting evidence. Never send those files, the profile, or a gap report to the Jobs MCP service, a shared repository, or notification channels. If the user is using a hosted assistant, explain that their own assistant may process the files; this workflow itself has no upload step.

1. Extract one factual claim at a time into local `cv/resume.json` using the [career record format](../../docs/career-evidence.md). Include roles, employers, responsibilities, accomplishments, projects, education, credentials, and a detailed inventory of knowledge, skills, abilities and experience. Preserve original names, date precision, units and outcomes. Link every claim to a source and a page, heading, bullet, or other locator. Link a skill to the work that demonstrates it, not just to a normalized label. Distinguish a self-described skill from something demonstrated in a project or supported by third-party evidence.
2. Mark the extracted claims pending. Ask the owner to review ambiguous dates, employer names, scope, authorship, outcome measures and mappings. Never invent or infer accomplishments, quantified outcomes, titles, duration, or proficiency from adjacent text. Only mark a claim confirmed with the owner's approval. A confirmed résumé claim is still self-reported unless independent evidence is recorded. Keep unconfirmed suggestions out of derived résumés.
3. Validate the draft locally with `python3 -m aijobs.career validate cv/resume.json`. For a job, save only the job's public requirements as a separate file and run `python3 -m aijobs.career gap cv/resume.json requirements.json`. Use the report to ask for missing evidence or decide what to build or learn. Show transferable or related experience as a suggestion, not an exact match.
4. To tailor, run `python3 -m aijobs.career select cv/resume.json requirements.json`. Use the confirmed facts to reorder or rephrase the résumé for the role without adding new claims. Return a draft and mapping to claim IDs for review. Keep the original record unchanged. Never submit an application or publish the résumé automatically.
