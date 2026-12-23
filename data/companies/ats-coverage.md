# Which companies have a public job board we can read (2026-12-23)

## Executive summary

**What this is.** The result of asking six public applicant-tracking-system APIs (Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee) whether each of the 2574 companies in `companies.csv` has a board.
**What was found.** **703 companies (27%) have a confirmed readable board, listing 83,590 postings on the probe day.** 37 more have a board that could not be confirmed as theirs (kept out of collection until a person looks). **1834 (71%) have no board on any of the six**, which does not mean they have no jobs: it means they use a system we cannot yet read (Workday, iCIMS, Taleo, SuccessFactors, Oracle, or their own site).
**Workable was not read.** The first probe was unthrottled and Workable answered HTTP 429 with a Retry-After of about 23 hours, so every Workable check in this file is an error, not a 'no'. Companies hosted there (Hugging Face and similar) are counted below as having no board when they may have one.
**Read it carefully.** A company is *confirmed* only when the board names itself as that company or its ad text mentions it. A bare slug match is not evidence. The sector table below is dominated by who uses these six systems (startups and tech), not by who hires SEIS graduates; banks, hospitals, consultancies and government are mostly in the *no board* group because they use Workday-class systems.

## Coverage by sector

| Sector | Companies | Confirmed board | Share |
|---|---:|---:|---:|
| software | 605 | 243 | 40% |
| ai | 400 | 186 | 46% |
| health | 259 | 40 | 15% |
| finance | 227 | 21 | 9% |
| data | 174 | 70 | 40% |
| consulting | 159 | 13 | 8% |
| media | 149 | 26 | 17% |
| retail | 139 | 28 | 20% |
| regional | 109 | 23 | 21% |
| energy | 107 | 15 | 14% |
| nonprofit | 92 | 10 | 10% |
| travel | 81 | 19 | 23% |
| hardware | 73 | 9 | 12% |

## By ATS (confirmed boards)

| ATS | Companies | Postings on probe day |
|---|---:|---:|
| greenhouse | 378 | 36,164 |
| ashby | 202 | 9,439 |
| smartrecruiters | 72 | 33,428 |
| lever | 44 | 4,434 |
| recruitee | 7 | 125 |

## Largest confirmed boards

| Company | ATS | Postings |
|---|---|---:|
| Domino's | smartrecruiters | 25203 |
| SpaceX | greenhouse | 3628 |
| Anduril | greenhouse | 2650 |
| AbbVie | smartrecruiters | 2149 |
| Carvana | greenhouse | 1488 |
| OpenAI | ashby | 891 |
| Veeva Systems | lever | 860 |
| Veeva | lever | 860 |
| Intuitive Surgical | smartrecruiters | 843 |
| Delivery Hero | smartrecruiters | 794 |
| Gopuff | lever | 755 |
| Anthropic | greenhouse | 736 |
| KIPP | smartrecruiters | 734 |
| Databricks | greenhouse | 729 |
| Stripe | greenhouse | 726 |
| Accenture Federal Services | greenhouse | 691 |
| Coupang | greenhouse | 658 |
| Lucid Motors | greenhouse | 616 |
| Rocket Lab | greenhouse | 587 |
| Expeditors | smartrecruiters | 575 |
| Cloudflare | greenhouse | 552 |
| MongoDB | greenhouse | 445 |
| Accor | smartrecruiters | 442 |
| Lyra Health | lever | 423 |
| Grab | smartrecruiters | 412 |
| Hearst | greenhouse | 410 |
| Esri | greenhouse | 406 |
| Snowflake | ashby | 399 |
| Datadog | greenhouse | 392 |
| DoorDash | greenhouse | 391 |
| Braze | greenhouse | 389 |
| Experian | smartrecruiters | 382 |
| Harvard University | smartrecruiters | 367 |
| Western Digital | smartrecruiters | 359 |
| Saronic | ashby | 341 |
| CoreWeave | greenhouse | 335 |
| HelloFresh | greenhouse | 333 |
| Zscaler | greenhouse | 332 |
| Okta | greenhouse | 327 |
| Elastic | greenhouse | 319 |

## Boards found but not confirmed as the company's (a person must look)

| Company | Candidate | Postings | Why not confirmed |
|---|---|---:|---|
| 1X Technologies | ashby/1x | 143 | unverified |
| 1X Technologies | workable/1x_technologies | 2 | board-name-MISMATCH (board says: Workable) |
| Ampere | recruitee/ampere | 15 | board-name-MISMATCH (board says: Ampère) |
| Ava Labs | ashby/ava-labs | 11 | unverified |
| BambooHR | recruitee/bamboohr | 2 | board-name-MISMATCH (board says: Cycle HR - Sandbox) |
| CMS | recruitee/cms | 28 | board-name-MISMATCH (board says: CMS Derks Star Busmann N.V.) |
| Cambridge Mobile Telematics | greenhouse/cambridgemobiletelematics | 23 | board-name-MISMATCH (board says: CMT.AI) |
| Code.org | greenhouse/codeorg | 2 | board-name-MISMATCH (board says: CodeAI) |
| DOE | ashby/doe | 3 | unverified |
| Disney | greenhouse/disney | 1 | board-name-MISMATCH (board says: Sgt. Pepper's Lonely Hearts Club Band) |
| EasyPost | recruitee/easypost | 3 | board-name-MISMATCH (board says: Postalia Belgium NV) |
| Ema | ashby/ema | 38 | unverified |
| Fox | greenhouse/fox | 7 | board-name-MISMATCH (board says: Fox Creek Veterinary Hospital - Wildwood) |
| Hex | ashby/hex | 42 | unverified |
| Intercom | greenhouse/intercom | 161 | board-name-MISMATCH (board says: Fin) |
| LinkedIn | lever/linkedin | 23 | unverified |
| Loop Returns | lever/loopreturns | 4 | unverified |
| Luma AI | ashby/lumaai | 12 | unverified |
| Meta | recruitee/meta | 1 | board-name-MISMATCH (board says: Addis Ababa University) |
| Mux | ashby/mux | 1 | unverified |
| Oliver Wyman | lever/oliverwyman | 2 | unverified |
| Opploans | greenhouse/opploans | 4 | board-name-MISMATCH (board says: OppFi) |
| Oura | greenhouse/oura | 97 | board-name-MISMATCH (board says: ŌURA) |
| Pure Storage | greenhouse/purestorage | 465 | board-name-MISMATCH (board says: Everpure) |
| R/GA | greenhouse/rga | 15 | board-name-MISMATCH (board says: R/GA Careers Page) |
| RWS | lever/rws | 132 | unverified |
| Radix | recruitee/radix | 4 | board-name-MISMATCH (board says: Superlinear) |
| Reka AI | ashby/reka | 3 | unverified |
| Rho | ashby/rho | 45 | unverified |
| Ro | lever/ro | 52 | unverified |
| SAS Institute | greenhouse/sas | 3 | board-name-MISMATCH (board says: Superior Alarm Systems) |
| SES AI | greenhouse/sesai | 44 | board-name-MISMATCH (board says: SES) |
| SRI International | recruitee/sri | 8 | board-name-MISMATCH (board says: SRI Rechtsanwaltsgesellschaft mbH) |
| TRM Labs | ashby/trm-labs | 80 | unverified |
| USC | greenhouse/usc | 2 | board-name-MISMATCH (board says: Urban Sports Club) |
| Wunderman Thompson | greenhouse/wundermanthompson | 431 | board-name-MISMATCH (board says: VML) |
| a16z crypto | ashby/a16z-crypto | 1 | unverified |
| n8n | ashby/n8n | 76 | unverified |
