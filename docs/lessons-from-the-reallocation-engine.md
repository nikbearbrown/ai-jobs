# Lessons from the Reallocation Engine

## Executive summary

**What this is.** [The Reallocation Engine](https://github.com/nikbearbrown/the-reallocation-engine) was the prototype for AI Jobs. It isn't being updated. AI Jobs takes its place: skills that take the Jobs MCP output and help a person build their own job-search repository. This page records what the prototype taught us, both what worked and what didn't, so AI Jobs keeps the first and avoids the second.

**Why read it.** Read it before you change a skill, a file format or the private tracker template. Each lesson says what happened in the prototype and what AI Jobs does instead.

**What it found so far.** Five lessons, all about how data is stored, each checked on December 9, 2026. They led to rule 6 in the [README](../README.md#rules-this-repo-keeps): data is JSON, and Markdown is written from it for people. This page is a start, not a full review of the prototype.

## What worked, and AI Jobs keeps

**1. The résumé is verified data, and every other résumé is derived from it.** The prototype's [profile design](https://github.com/nikbearbrown/the-reallocation-engine/blob/main/docs/search-profile-design.md) turned the résumé into `resume.json`, had the person confirm it field by field, and generated tailored versions only from confirmed fields. A tailored résumé chooses which verified facts to show. It never writes new ones. AI Jobs keeps this in [cv-to-json](../skills/cv-to-json/SKILL.md) and [career evidence](career-evidence.md).

**2. Ask what the person wants to do, not which companies they like.** Companies come out of the search. They don't go into it. AI Jobs starts from target roles and preferences in [personal-job-search](../skills/personal-job-search/SKILL.md) for the same reason.

## What went wrong, and what AI Jobs does instead

**3. People hand-edited YAML configuration.** The prototype stored the search profile and the boards to watch as YAML (`search/profile.yml`, `search/portals.yml`, `data/synonyms/titles.yml`), and its first tutorial had students edit them by hand. Its own design document called this a flaw. Turning "ML engineering roles at sponsor companies" into a typo-free, synonym-complete file is work for a script, not for a person. **AI Jobs:** the skill writes JSON, the person reviews it, and YAML appears only where a tool requires it.

**4. A file name became a contract before the format was settled.** Student scripts written against the prototype read `profile.yml` with a YAML library. After that, the name and the format couldn't change without breaking their work. **AI Jobs:** settle the format first (JSON), name the file after its format, and treat a published file name as a contract.

**5. Facts were kept only in Markdown tables.** The prototype's gap analyses were hand-written `gaps.md` tables (see the [example persona pack](https://github.com/nikbearbrown/the-reallocation-engine/tree/main/search/examples/aarav-patel)), so no script could check, count or update a gap. The public demo [xiong-diljit-bear-brown](https://github.com/nikbearbrown/xiong-diljit-bear-brown) copied the pattern in `gap-analysis/README.md`. **AI Jobs:** `python3 -m aijobs.career gap` already writes a JSON report. Keep that file as the record and write the readable page from it, as the [private tracker template](private-tracker-template.md) now says.

**Related: a file named for the wrong format misleads people.** The demo kept JSON in `profile/profile.yml` so Python's standard library could read it, but the name made people look for YAML. It was renamed to `profile/profile.json` on December 9, 2026. Name a file for what it contains.

## Adding a lesson

Add a lesson when the prototype shows something AI Jobs should keep or avoid. For each one, say what happened, link the prototype file or commit, say what AI Jobs does instead, and give the date you checked it. Keep personal data, student names and private repositories out of this page.
