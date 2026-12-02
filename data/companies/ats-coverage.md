# Which companies have a public job board we can read (2026-12-02)

## Executive summary

**What this is.** The result of asking six public applicant-tracking-system APIs (Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee) whether each of the 2574 companies in `companies.csv` has a board.
**What was found.** **718 companies (27%) have a confirmed readable board, listing 85,263 postings on the probe day.** 38 more have a board that could not be confirmed as theirs (kept out of collection until a person looks). **1818 (70%) have no board on any of the six**, which does not mean they have no jobs: it means they use a system we cannot yet read (Workday, iCIMS, Taleo, SuccessFactors, Oracle, or their own site).
**Workable was not read.** The first probe was unthrottled and Workable answered HTTP 429 with a Retry-After of about 23 hours, so every Workable check in this file is an error, not a 'no'. Companies hosted there (Hugging Face and similar) are counted below as having no board when they may have one.
**Read it carefully.** A company is *confirmed* only when the board names itself as that company or its ad text mentions it. A bare slug match is not evidence. The sector table below is dominated by who uses these six systems (startups and tech), not by who hires SEIS graduates; banks, hospitals, consultancies and government are mostly in the *no board* group because they use Workday-class systems.

## Coverage by sector

| Sector | Companies | Confirmed board | Share |
|---|---:|---:|---:|
| software | 605 | 247 | 40% |
| ai | 400 | 190 | 47% |
| health | 259 | 40 | 15% |
| finance | 227 | 22 | 9% |
| data | 174 | 71 | 40% |
| consulting | 159 | 13 | 8% |
| media | 149 | 27 | 18% |
| retail | 139 | 31 | 22% |
| regional | 109 | 24 | 22% |
| energy | 107 | 15 | 14% |
| nonprofit | 92 | 10 | 10% |
| travel | 81 | 19 | 23% |
| hardware | 73 | 9 | 12% |

## By ATS (confirmed boards)

| ATS | Companies | Postings on probe day |
|---|---:|---:|
| greenhouse | 389 | 36,780 |
| ashby | 200 | 9,540 |
| smartrecruiters | 75 | 34,198 |
| lever | 47 | 4,617 |
| recruitee | 7 | 128 |

## Largest confirmed boards

| Company | ATS | Postings |
|---|---|---:|
| Domino's | smartrecruiters | 25253 |
| SpaceX | greenhouse | 3271 |
| Anduril | greenhouse | 2625 |
| AbbVie | smartrecruiters | 1987 |
| Carvana | greenhouse | 1544 |
| ServiceNow | smartrecruiters | 954 |
| Databricks | greenhouse | 886 |
| Veeva Systems | lever | 876 |
| Veeva | lever | 876 |
| OpenAI | ashby | 863 |
| Intuitive Surgical | smartrecruiters | 858 |
| Delivery Hero | smartrecruiters | 786 |
| Stripe | greenhouse | 765 |
| Gopuff | lever | 747 |
| Accenture Federal Services | greenhouse | 709 |
| Coupang | greenhouse | 669 |
| Anthropic | greenhouse | 634 |
| KIPP | smartrecruiters | 616 |
| Rocket Lab | greenhouse | 559 |
| Cloudflare | greenhouse | 541 |
| Expeditors | smartrecruiters | 534 |
| Lucid Motors | greenhouse | 513 |
| Esri | greenhouse | 468 |
| Accor | smartrecruiters | 464 |
| Grab | smartrecruiters | 438 |
| MongoDB | greenhouse | 423 |
| Experian | smartrecruiters | 416 |
| Lyra Health | lever | 415 |
| Hearst | greenhouse | 397 |
| DoorDash | greenhouse | 391 |
| Datadog | greenhouse | 387 |
| Snowflake | ashby | 385 |
| Zscaler | greenhouse | 385 |
| Harvey | ashby | 379 |
| Harvard University | smartrecruiters | 365 |
| Elastic | greenhouse | 364 |
| Okta | greenhouse | 364 |
| Braze | greenhouse | 361 |
| HelloFresh | greenhouse | 354 |
| Waymo | greenhouse | 353 |

## Boards found but not confirmed as the company's (a person must look)

| Company | Candidate | Postings | Why not confirmed |
|---|---|---:|---|
| 1X Technologies | ashby/1x | 117 | unverified |
| 1X Technologies | workable/1x_technologies | 2 | board-name-MISMATCH (board says: Workable) |
| Ampere | recruitee/ampere | 16 | board-name-MISMATCH (board says: Ampère) |
| Applied Systems | ashby/appliedsystems | 3 | unverified |
| Applied Systems | ashby/applied-systems | 3 | unverified |
| Ava Labs | ashby/ava-labs | 9 | unverified |
| BP | recruitee/bp | 1 | board-name-MISMATCH (board says: Black Propeller) |
| BambooHR | recruitee/bamboohr | 2 | board-name-MISMATCH (board says: Cycle HR - Sandbox) |
| CMS | recruitee/cms | 28 | board-name-MISMATCH (board says: CMS Derks Star Busmann N.V.) |
| Code.org | greenhouse/codeorg | 3 | board-name-MISMATCH (board says: CodeAI) |
| DOE | ashby/doe | 3 | unverified |
| Disney | greenhouse/disney | 1 | board-name-MISMATCH (board says: Sgt. Pepper's Lonely Hearts Club Band) |
| EasyPost | recruitee/easypost | 9 | board-name-MISMATCH (board says: Postalia Belgium NV) |
| Ema | ashby/ema | 39 | unverified |
| Fox | greenhouse/fox | 8 | board-name-MISMATCH (board says: Fox Creek Veterinary Hospital - Wildwood) |
| Hex | ashby/hex | 45 | unverified |
| Intercom | greenhouse/intercom | 130 | board-name-MISMATCH (board says: Fin) |
| LinkedIn | lever/linkedin | 23 | unverified |
| Loop Returns | lever/loopreturns | 3 | unverified |
| Luma AI | ashby/lumaai | 11 | unverified |
| Meta | recruitee/meta | 1 | board-name-MISMATCH (board says: Addis Ababa University) |
| Mux | ashby/mux | 1 | unverified |
| Oliver Wyman | lever/oliverwyman | 2 | unverified |
| Opploans | greenhouse/opploans | 4 | board-name-MISMATCH (board says: OppFi) |
| Oura | greenhouse/oura | 97 | board-name-MISMATCH (board says: ŌURA) |
| Pure Storage | greenhouse/purestorage | 422 | board-name-MISMATCH (board says: Everpure) |
| R/GA | greenhouse/rga | 13 | board-name-MISMATCH (board says: R/GA Careers Page) |
| RWS | lever/rws | 137 | unverified |
| Radix | recruitee/radix | 5 | board-name-MISMATCH (board says: Superlinear) |
| Reka AI | ashby/reka | 3 | unverified |
| Rho | ashby/rho | 49 | unverified |
| Ro | lever/ro | 54 | unverified |
| SAS Institute | greenhouse/sas | 3 | board-name-MISMATCH (board says: Superior Alarm Systems) |
| SES AI | greenhouse/sesai | 43 | board-name-MISMATCH (board says: SES) |
| SRI International | recruitee/sri | 8 | board-name-MISMATCH (board says: SRI Rechtsanwaltsgesellschaft mbH) |
| TRM Labs | ashby/trm-labs | 118 | unverified |
| USC | greenhouse/usc | 1 | board-name-MISMATCH (board says: Urban Sports Club) |
| Wunderman Thompson | greenhouse/wundermanthompson | 394 | board-name-MISMATCH (board says: VML) |
| a16z crypto | ashby/a16z-crypto | 1 | unverified |
| n8n | ashby/n8n | 87 | unverified |
