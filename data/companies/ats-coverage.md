# Which companies have a public job board we can read (2026-12-16)

## Executive summary

**What this is.** The result of asking six public applicant-tracking-system APIs (Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee) whether each of the 2574 companies in `companies.csv` has a board.
**What was found.** **709 companies (27%) have a confirmed readable board, listing 83,855 postings on the probe day.** 38 more have a board that could not be confirmed as theirs (kept out of collection until a person looks). **1827 (70%) have no board on any of the six**, which does not mean they have no jobs: it means they use a system we cannot yet read (Workday, iCIMS, Taleo, SuccessFactors, Oracle, or their own site).
**Workable was not read.** The first probe was unthrottled and Workable answered HTTP 429 with a Retry-After of about 23 hours, so every Workable check in this file is an error, not a 'no'. Companies hosted there (Hugging Face and similar) are counted below as having no board when they may have one.
**Read it carefully.** A company is *confirmed* only when the board names itself as that company or its ad text mentions it. A bare slug match is not evidence. The sector table below is dominated by who uses these six systems (startups and tech), not by who hires SEIS graduates; banks, hospitals, consultancies and government are mostly in the *no board* group because they use Workday-class systems.

## Coverage by sector

| Sector | Companies | Confirmed board | Share |
|---|---:|---:|---:|
| software | 605 | 246 | 40% |
| ai | 400 | 187 | 46% |
| health | 259 | 40 | 15% |
| finance | 227 | 21 | 9% |
| data | 174 | 70 | 40% |
| consulting | 159 | 13 | 8% |
| media | 149 | 26 | 17% |
| retail | 139 | 29 | 20% |
| regional | 109 | 24 | 22% |
| energy | 107 | 15 | 14% |
| nonprofit | 92 | 10 | 10% |
| travel | 81 | 19 | 23% |
| hardware | 73 | 9 | 12% |

## By ATS (confirmed boards)

| ATS | Companies | Postings on probe day |
|---|---:|---:|
| greenhouse | 384 | 36,427 |
| ashby | 202 | 9,481 |
| smartrecruiters | 72 | 33,377 |
| lever | 44 | 4,440 |
| recruitee | 7 | 130 |

## Largest confirmed boards

| Company | ATS | Postings |
|---|---|---:|
| Domino's | smartrecruiters | 25213 |
| SpaceX | greenhouse | 3527 |
| Anduril | greenhouse | 2614 |
| AbbVie | smartrecruiters | 2122 |
| Carvana | greenhouse | 1510 |
| OpenAI | ashby | 902 |
| Veeva Systems | lever | 874 |
| Veeva | lever | 874 |
| Intuitive Surgical | smartrecruiters | 839 |
| Delivery Hero | smartrecruiters | 796 |
| Databricks | greenhouse | 787 |
| Gopuff | lever | 760 |
| Stripe | greenhouse | 736 |
| Anthropic | greenhouse | 721 |
| Accenture Federal Services | greenhouse | 682 |
| Coupang | greenhouse | 674 |
| KIPP | smartrecruiters | 665 |
| Lucid Motors | greenhouse | 597 |
| Expeditors | smartrecruiters | 583 |
| Rocket Lab | greenhouse | 556 |
| Cloudflare | greenhouse | 554 |
| Accor | smartrecruiters | 453 |
| MongoDB | greenhouse | 450 |
| Grab | smartrecruiters | 420 |
| Hearst | greenhouse | 418 |
| Experian | smartrecruiters | 417 |
| Esri | greenhouse | 414 |
| Snowflake | ashby | 405 |
| Datadog | greenhouse | 403 |
| Braze | greenhouse | 403 |
| Lyra Health | lever | 400 |
| DoorDash | greenhouse | 394 |
| Harvard University | smartrecruiters | 359 |
| Western Digital | smartrecruiters | 354 |
| Zscaler | greenhouse | 350 |
| HelloFresh | greenhouse | 347 |
| Harvey | ashby | 342 |
| Okta | greenhouse | 340 |
| Legora | ashby | 334 |
| CoreWeave | greenhouse | 331 |

## Boards found but not confirmed as the company's (a person must look)

| Company | Candidate | Postings | Why not confirmed |
|---|---|---:|---|
| 1X Technologies | ashby/1x | 137 | unverified |
| 1X Technologies | workable/1x_technologies | 2 | board-name-MISMATCH (board says: Workable) |
| Ampere | recruitee/ampere | 17 | board-name-MISMATCH (board says: Ampère) |
| Applied Systems | ashby/applied-systems | 3 | unverified |
| Ava Labs | ashby/ava-labs | 10 | unverified |
| BP | recruitee/bp | 1 | board-name-MISMATCH (board says: Black Propeller) |
| BambooHR | recruitee/bamboohr | 2 | board-name-MISMATCH (board says: Cycle HR - Sandbox) |
| CMS | recruitee/cms | 29 | board-name-MISMATCH (board says: CMS Derks Star Busmann N.V.) |
| Code.org | greenhouse/codeorg | 2 | board-name-MISMATCH (board says: CodeAI) |
| DOE | ashby/doe | 3 | unverified |
| Disney | greenhouse/disney | 1 | board-name-MISMATCH (board says: Sgt. Pepper's Lonely Hearts Club Band) |
| EasyPost | recruitee/easypost | 7 | board-name-MISMATCH (board says: Postalia Belgium NV) |
| Ema | ashby/ema | 41 | unverified |
| Fox | greenhouse/fox | 7 | board-name-MISMATCH (board says: Fox Creek Veterinary Hospital - Wildwood) |
| Hex | ashby/hex | 41 | unverified |
| Intercom | greenhouse/intercom | 151 | board-name-MISMATCH (board says: Fin) |
| LinkedIn | lever/linkedin | 23 | unverified |
| Loop Returns | lever/loopreturns | 3 | unverified |
| Luma AI | ashby/lumaai | 10 | unverified |
| Meta | recruitee/meta | 1 | board-name-MISMATCH (board says: Addis Ababa University) |
| Mux | ashby/mux | 1 | unverified |
| Oliver Wyman | lever/oliverwyman | 2 | unverified |
| Opploans | greenhouse/opploans | 3 | board-name-MISMATCH (board says: OppFi) |
| Oura | greenhouse/oura | 101 | board-name-MISMATCH (board says: ŌURA) |
| Pure Storage | greenhouse/purestorage | 458 | board-name-MISMATCH (board says: Everpure) |
| R/GA | greenhouse/rga | 15 | board-name-MISMATCH (board says: R/GA Careers Page) |
| RWS | lever/rws | 131 | unverified |
| Radix | recruitee/radix | 5 | board-name-MISMATCH (board says: Superlinear) |
| Reka AI | ashby/reka | 3 | unverified |
| Rho | ashby/rho | 49 | unverified |
| Ro | lever/ro | 54 | unverified |
| SAS Institute | greenhouse/sas | 3 | board-name-MISMATCH (board says: Superior Alarm Systems) |
| SES AI | greenhouse/sesai | 44 | board-name-MISMATCH (board says: SES) |
| SRI International | recruitee/sri | 8 | board-name-MISMATCH (board says: SRI Rechtsanwaltsgesellschaft mbH) |
| TRM Labs | ashby/trm-labs | 83 | unverified |
| USC | greenhouse/usc | 4 | board-name-MISMATCH (board says: Urban Sports Club) |
| Wunderman Thompson | greenhouse/wundermanthompson | 414 | board-name-MISMATCH (board says: VML) |
| a16z crypto | ashby/a16z-crypto | 1 | unverified |
| n8n | ashby/n8n | 78 | unverified |
