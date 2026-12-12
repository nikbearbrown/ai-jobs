# Getting started: Xiong Diljit Bear Brown

[Open the canonical Xiong tracker](https://github.com/nikbearbrown/xiong-diljit-bear-brown). See his [canonical CV](https://github.com/nikbearbrown/xiong-diljit-bear-brown/blob/main/cv/resume.json), [full profile](https://github.com/nikbearbrown/xiong-diljit-bear-brown/blob/main/profile/profile.json), and [full gap analysis](https://github.com/nikbearbrown/xiong-diljit-bear-brown/tree/main/gap-analysis). Xiong’s résumé, portfolio and choices are fictional. The linked employer and posting are real. This is a teaching subset of the canonical tracker, not a second candidate or a different search.

## 1. Upload the résumé and review what the assistant extracted

**Xiong:** “Create my résumé JSON from this CV. TraceLens is a prototype, not a production service.”

**Assistant:** “I saved [cv/resume.json](cv/resume.json). Please check the Python toolkit entry and the TraceLens project. I’ll keep the statistical evidence pending until you confirm what you measured.”

Xiong confirms the Python entry and TraceLens prototype description. That changes their status to `confirmed`; it does not verify professional proficiency. The CSV/results interpretation and statistical scope remain pending. Nothing about desired jobs goes into the résumé.

## 2. Make the profile by talking

**Xiong:** “Start with Software Developers as my occupation. AI Evaluations Engineer is my first choice; Human–AI Interface Engineer is adjacent. Add Anthropic and Ai2 to explore. Boston first, but I’m open to considering other U.S. locations.”

**Assistant:** “I saved those choices in [profile/profile.json](profile/profile.json). Ai2 is an organization, not an application. I left start date and employment type blank.”

The [full profile](https://github.com/nikbearbrown/xiong-diljit-bear-brown/blob/main/profile/profile.json) shows more options once Xiong has chosen them. The [AI Evaluations Engineer role page](https://github.com/nikbearbrown/xiong-diljit-bear-brown/blob/main/occupations/software-developers/roles/ai-evaluations-engineer.md) lives under Software Developers; it is not a vacancy.

## 3. Compare one real target and choose the next project

**[Open the Anthropic listing](https://job-boards.greenhouse.io/anthropic/jobs/5198255008)**: Research Engineer, Post-Training Model Evaluations, San Francisco or Seattle. Checked December 12, 2026. It is a stretch example for Xiong, not a recommended Boston vacancy; verify availability before applying.

| Posting evidence | What the fictional résumé shows | Next action |
| --- | --- | --- |
| Evaluation of models at scale, in a production setting | TraceLens demonstrates a review flow, not production model evaluation. Exact demand is not documented. | Start with a frozen held-out test set, two reviewers, a baseline, and repeatable regression results. Keep the production-scale gap open. |
| Strong Python skills | The résumé lists Python. The confirmed record shows the skill is documented, not that the desired level is proven. | Put a small evaluation harness in a shareable repository with tests and one command to reproduce the output. |
| Statistics and experimental design listed as a plus | The Who Benefits? example shows rates and denominators; proposed evidence is still pending review. | Confirm the comparison design and add the sample sizes and uncertainty to a short methods note. |

**What to do first:** Build the reproducible evaluation harness and write down what it does not prove. Keep searching for Boston-area roles separately. No application is made.

## Run the example

From the AI Jobs toolkit root:

```sh
python3 -m aijobs.career validate docs/examples/xiong/cv/resume.json
python3 -m aijobs.career gap docs/examples/xiong/cv/resume.json docs/examples/xiong/job-requirements.json
```

The [saved report](gap-report.json) records one documented match, one item pending review, and one item not documented. The [requirements snapshot](job-requirements.json) is a short paraphrase of the real posting, not a copy of the whole ad. The command runs locally and does not use the profile as evidence.
