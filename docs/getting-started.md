# Getting started with AI Jobs

Open your own local workspace in Claude Code or Codex and select the [Personal Job Search skill](../skills/personal-job-search/SKILL.md). You do not need to create a repository, turn on Jobs MCP, or set up alerts.

> Help me get started with AI Jobs. Use my résumé to draft cv/resume.json and show me what to verify. Then interview me to build profile/profile.json. Once I’ve reviewed my résumé and picked a target, compare the requirements with my evidence and give me the highest-value next steps.

1. **Add and check your résumé.** Supply a résumé file, paste it, or tell the assistant your work and education history. It writes `cv/resume.json` using the [career evidence format](career-evidence.md) and marks extracted claims pending. Check facts, dates, outcomes, and evidence links before confirming them. Flag a truncated entry or missing detail instead of filling it in. Do not put career goals in this file.
2. **Build your profile by talking.** The assistant creates `profile/profile.json` from [the blank example](examples/search-profile.json) if it does not already exist. You can say “Add Software Developers as an occupation, React Developer as a role, and Northeastern’s RIVeR Lab as an organization to explore.” It should confirm ambiguous names or mappings and show the changes it saved. You can add, remove, or reprioritize targets and specify location, work mode, employment type, and start timing. A company, university, nonprofit, or lab is a type of organization. An occupation is a broad line of work, a role is a narrower kind of work, and a job is an actual posting. Suggested targets stay outside the saved profile until you choose them.
3. **Find the gap and choose what to do.** Once résumé evidence is reviewed and you’ve chosen a target, the assistant makes an initial `gap-analysis/` report. If you have no exact posting, it uses a sourced occupation or role as an exploratory baseline and marks it as such. For an exact posting, distinguish required and preferred qualifications. For each important gap, show the requirement and source, what evidence you already have or may have forgotten to add, and one concrete way to build or demonstrate what is missing. Never treat “not documented” as “you can’t do this.”

4. **Prepare correspondence and interviews.** Use [Correspondence](../skills/correspondence/SKILL.md) before responding to recruiters, hiring managers, interviewers, referral contacts, or research supervisors. Verify the exact name spelling and pronunciation rather than guessing; Nik and Nick are not interchangeable. Recover prior contact and the actual request from authorized sources. Ask for private notes and a separately labeled draft; review before sending. Never put private notes in an application, public repository, or Jobs MCP request.

## Worked example: Xiong Diljit Bear Brown

[Run the canonical fictional example](examples/xiong/README.md). See what Xiong says to the assistant, how he reviews the résumé and chooses targets, and how a real job listing leads to a concrete next project.

A résumé, search preferences, and gap analyses are separate local records. Existing files are reviewed, not overwritten. Jobs MCP receives only relevant search criteria, not those files; your own assistant provider may process the files you choose to supply. Private GitHub sync, approved employer-board collection, and notifications are optional next steps. The skill does not submit applications or contact employers.

[Private tracker layout](private-tracker-template.md) · [Evidence format and local comparisons](career-evidence.md)
