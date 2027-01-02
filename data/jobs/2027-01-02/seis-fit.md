# SEIS-fit postings in the 2027-01-02 collection

## Executive summary

**What this is.** The 82,004 open postings read from 697 confirmed company boards on 2027-01-02, sorted by whether the *title* looks like work a SEIS graduate is hired into.
**What was found.** 22,258 of 56,827 postings (39%) have a title in a SEIS title family (counted without Domino's, whose 25,177 store-level postings would otherwise be 30% of everything). **1,690 are marked entry-level or internship by their title, 1,080 of them in the United States** (list in `entry-level.csv`).
**How far to trust it.** Title only. A title with no level word says nothing about experience required, so 'entry-level' undercounts what a new graduate could actually apply for and the bulk of the roles are simply unlabelled. Location is read from the text the board gave (US states or 'United States'), not geocoded. Only companies on Greenhouse, Lever, Ashby, SmartRecruiters and Recruitee are here; most banks, hospitals, consultancies and government sit on systems not yet read (see `data/companies/ats-coverage.md`).

## By title family

| Family | Postings | Entry | Intern | Largest employers (postings) |
|---|---:|---:|---:|---|
| software-engineering | 6,919 | 137 | 136 | Anduril (385), SpaceX (355), OpenAI (181), Palantir (156) |
| product-management | 2,796 | 32 | 7 | Gopuff (322), Anduril (155), Veeva (135), Stripe (85) |
| solutions-customer | 2,219 | 49 | 5 | Veeva (104), Cloudflare (74), Datadog (71), Snowflake (65) |
| cloud-devops-sre | 1,946 | 27 | 10 | SpaceX (252), Databricks (150), Anduril (91), Accenture Federal Services (81) |
| early-career | 1,027 | 279 | 685 | Carvana (106), SpaceX (57), AbbVie (51), One Medical (43) |
| security | 931 | 17 | 4 | SpaceX (129), Accenture Federal Services (34), Anduril (25), Coupang (25) |
| ai-engineering | 880 | 13 | 3 | OpenAI (100), Anthropic (60), Harvey (49), Databricks (45) |
| design-ux | 720 | 12 | 14 | SpaceX (71), Anduril (47), Intuitive Surgical (25), Stripe (16) |
| evals-quality | 676 | 20 | 10 | Anduril (181), SpaceX (71), Rocket Lab (39), Graphcore (26) |
| analytics | 628 | 11 | 10 | Anduril (30), Delivery Hero (28), Coupang (24), Accenture Federal Services (21) |
| research | 556 | 20 | 31 | Perplexity (60), Anthropic (52), Harvard University (20), Cohere (18) |
| data-science | 476 | 13 | 17 | Point72 (31), OpenAI (25), Grab (17), Natera (13) |
| robotics-cps | 470 | 8 | 15 | Anduril (141), SpaceX (82), Rocket Lab (30), Skydio (27) |
| data-engineering | 425 | 5 | 2 | Endava (32), Accenture Federal Services (23), SpaceX (19), Sezzle (16) |
| ml-engineering | 406 | 5 | 13 | Waymo (27), Reddit (19), Coupang (15), Zoox (15) |
| it-enterprise | 350 | 39 | 2 | Accenture Federal Services (40), Veeva (34), Braze (18), Anduril (17) |
| marketing-brand | 318 | 5 | 1 | AbbVie (18), Veeva (16), Qualtrics (11), Stripe (11) |
| devrel-education | 192 | 9 | 3 | Anduril (21), DataCamp (10), Elastic (9), SpaceX (8) |
| gamedev-graphics | 89 | 4 | 2 | Riot Games (27), Epic Games (20), Scopely (13), Supercell (4) |
| hpc-ai-infra | 79 | 3 | 0 | Nebius (14), CoreWeave (13), Vultr (8), SpaceX (7) |
| ai-governance-risk | 52 | 2 | 1 | Anthropic (14), SpaceX (6), Carta (5), Handshake (2) |
| fintech-quant | 48 | 1 | 1 | Point72 (6), Sezzle (6), Man Group (4), SpaceX (3) |
| healthcare-ai | 27 | 6 | 0 | AbbVie (10), Anduril (5), Intuitive Surgical (3), Harvard University (2) |
| search-nlp | 11 | 0 | 0 | Jane Street (2), NICE (2), CACI (2), ElevenLabs (1) |
| ai-training-data | 10 | 0 | 0 | Cohere (4), SpaceX (2), Five9 (1), Rhombus Power (1) |
| public-sector-research | 7 | 1 | 0 | Anduril (6), Cloudflare (1) |

## Companies with the most SEIS-fit postings

| Company | SEIS-fit | Entry/intern |
|---|---:|---:|
| Anduril | 1247 | 70 |
| SpaceX | 1203 | 59 |
| OpenAI | 494 | 0 |
| Databricks | 439 | 19 |
| Accenture Federal Services | 400 | 9 |
| Veeva | 377 | 66 |
| Anthropic | 363 | 1 |
| Stripe | 331 | 25 |
| Gopuff | 322 | 0 |
| Cloudflare | 272 | 8 |
| Palantir | 255 | 78 |
| Rocket Lab | 248 | 85 |
| Snowflake | 238 | 13 |
| Esri | 224 | 3 |
| MongoDB | 213 | 14 |
| Intuitive Surgical | 202 | 16 |
| Harvey | 201 | 1 |
| Nebius | 194 | 2 |
| AbbVie | 192 | 68 |
| Coupang | 190 | 3 |
| Waymo | 189 | 38 |
| Okta | 188 | 1 |
| Roblox | 184 | 13 |
| Canonical | 180 | 10 |
| Elastic | 179 | 0 |
| CoreWeave | 176 | 2 |
| Zscaler | 175 | 0 |
| Zoox | 168 | 19 |
| Grab | 167 | 11 |
| Braze | 157 | 13 |
| Lucid Motors | 154 | 47 |
| ClickHouse | 149 | 1 |
| Legora | 138 | 1 |
| Sezzle | 133 | 31 |
| Affirm | 130 | 11 |
| Point72 | 130 | 17 |
| Endava | 129 | 10 |
| Delivery Hero | 128 | 38 |
| Coinbase | 126 | 9 |
| Jane Street | 125 | 2 |
