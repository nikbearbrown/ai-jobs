# Which companies have a public job board we can read (2026-12-09)

## Executive summary

**What this is.** The result of asking six public applicant-tracking-system APIs (Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee) whether each of the 2574 companies in `companies.csv` has a board.
**What was found.** **713 companies (27%) have a confirmed readable board, listing 84,172 postings on the probe day.** 38 more have a board that could not be confirmed as theirs (kept out of collection until a person looks). **1823 (70%) have no board on any of the six**, which does not mean they have no jobs: it means they use a system we cannot yet read (Workday, iCIMS, Taleo, SuccessFactors, Oracle, or their own site).
**Workable was not read.** The first probe was unthrottled and Workable answered HTTP 429 with a Retry-After of about 23 hours, so every Workable check in this file is an error, not a 'no'. Companies hosted there (Hugging Face and similar) are counted below as having no board when they may have one.
**Read it carefully.** A company is *confirmed* only when the board names itself as that company or its ad text mentions it. A bare slug match is not evidence. The sector table below is dominated by who uses these six systems (startups and tech), not by who hires SEIS graduates; banks, hospitals, consultancies and government are mostly in the *no board* group because they use Workday-class systems.

## Coverage by sector

| Sector | Companies | Confirmed board | Share |
|---|---:|---:|---:|
| software | 605 | 245 | 40% |
| ai | 400 | 189 | 47% |
| health | 259 | 40 | 15% |
| finance | 227 | 22 | 9% |
| data | 174 | 71 | 40% |
| consulting | 159 | 13 | 8% |
| media | 149 | 27 | 18% |
| retail | 139 | 30 | 21% |
| regional | 109 | 24 | 22% |
| energy | 107 | 15 | 14% |
| nonprofit | 92 | 10 | 10% |
| travel | 81 | 19 | 23% |
| hardware | 73 | 8 | 10% |

## By ATS (confirmed boards)

| ATS | Companies | Postings on probe day |
|---|---:|---:|
| greenhouse | 386 | 36,526 |
| ashby | 202 | 9,539 |
| smartrecruiters | 72 | 33,427 |
| lever | 46 | 4,553 |
| recruitee | 7 | 127 |

## Largest confirmed boards

| Company | ATS | Postings |
|---|---|---:|
| Domino's | smartrecruiters | 25291 |
| SpaceX | greenhouse | 3401 |
| Anduril | greenhouse | 2627 |
| AbbVie | smartrecruiters | 2099 |
| Carvana | greenhouse | 1514 |
| Veeva Systems | lever | 883 |
| Veeva | lever | 883 |
| OpenAI | ashby | 881 |
| Intuitive Surgical | smartrecruiters | 846 |
| Databricks | greenhouse | 819 |
| Delivery Hero | smartrecruiters | 801 |
| Gopuff | lever | 755 |
| Stripe | greenhouse | 738 |
| Accenture Federal Services | greenhouse | 697 |
| Anthropic | greenhouse | 680 |
| Coupang | greenhouse | 668 |
| KIPP | smartrecruiters | 643 |
| Expeditors | smartrecruiters | 567 |
| Rocket Lab | greenhouse | 552 |
| Cloudflare | greenhouse | 540 |
| Lucid Motors | greenhouse | 537 |
| Esri | greenhouse | 451 |
| Accor | smartrecruiters | 448 |
| MongoDB | greenhouse | 433 |
| Grab | smartrecruiters | 424 |
| Experian | smartrecruiters | 421 |
| Snowflake | ashby | 418 |
| Hearst | greenhouse | 416 |
| DoorDash | greenhouse | 402 |
| Datadog | greenhouse | 395 |
| Lyra Health | lever | 389 |
| Braze | greenhouse | 382 |
| Harvard University | smartrecruiters | 369 |
| Elastic | greenhouse | 364 |
| Zscaler | greenhouse | 361 |
| Western Digital | smartrecruiters | 355 |
| Harvey | ashby | 350 |
| HelloFresh | greenhouse | 348 |
| Okta | greenhouse | 343 |
| Nebius | greenhouse | 341 |

## Boards found but not confirmed as the company's (a person must look)

| Company | Candidate | Postings | Why not confirmed |
|---|---|---:|---|
| 1X Technologies | ashby/1x | 123 | unverified |
| 1X Technologies | workable/1x_technologies | 1 | board-name-MISMATCH (board says: Workable) |
| Ampere | recruitee/ampere | 16 | board-name-MISMATCH (board says: Ampère) |
| Applied Systems | ashby/appliedsystems | 3 | unverified |
| Applied Systems | ashby/applied-systems | 3 | unverified |
| Ava Labs | ashby/ava-labs | 9 | unverified |
| BP | recruitee/bp | 1 | board-name-MISMATCH (board says: Black Propeller) |
| BambooHR | recruitee/bamboohr | 2 | board-name-MISMATCH (board says: Cycle HR - Sandbox) |
| CMS | recruitee/cms | 29 | board-name-MISMATCH (board says: CMS Derks Star Busmann N.V.) |
| Code.org | greenhouse/codeorg | 1 | board-name-MISMATCH (board says: CodeAI) |
| DOE | ashby/doe | 3 | unverified |
| Disney | greenhouse/disney | 1 | board-name-MISMATCH (board says: Sgt. Pepper's Lonely Hearts Club Band) |
| EasyPost | recruitee/easypost | 8 | board-name-MISMATCH (board says: Postalia Belgium NV) |
| Ema | ashby/ema | 39 | unverified |
| Fox | greenhouse/fox | 8 | board-name-MISMATCH (board says: Fox Creek Veterinary Hospital - Wildwood) |
| Hex | ashby/hex | 46 | unverified |
| Intercom | greenhouse/intercom | 134 | board-name-MISMATCH (board says: Fin) |
| LinkedIn | lever/linkedin | 23 | unverified |
| Loop Returns | lever/loopreturns | 3 | unverified |
| Luma AI | ashby/lumaai | 12 | unverified |
| Meta | recruitee/meta | 1 | board-name-MISMATCH (board says: Addis Ababa University) |
| Mux | ashby/mux | 1 | unverified |
| Oliver Wyman | lever/oliverwyman | 2 | unverified |
| Opploans | greenhouse/opploans | 3 | board-name-MISMATCH (board says: OppFi) |
| Oura | greenhouse/oura | 105 | board-name-MISMATCH (board says: ŌURA) |
| Pure Storage | greenhouse/purestorage | 449 | board-name-MISMATCH (board says: Everpure) |
| R/GA | greenhouse/rga | 14 | board-name-MISMATCH (board says: R/GA Careers Page) |
| RWS | lever/rws | 142 | unverified |
| Radix | recruitee/radix | 5 | board-name-MISMATCH (board says: Superlinear) |
| Reka AI | ashby/reka | 3 | unverified |
| Rho | ashby/rho | 46 | unverified |
| Ro | lever/ro | 54 | unverified |
| SAS Institute | greenhouse/sas | 3 | board-name-MISMATCH (board says: Superior Alarm Systems) |
| SES AI | greenhouse/sesai | 43 | board-name-MISMATCH (board says: SES) |
| SRI International | recruitee/sri | 8 | board-name-MISMATCH (board says: SRI Rechtsanwaltsgesellschaft mbH) |
| TRM Labs | ashby/trm-labs | 109 | unverified |
| USC | greenhouse/usc | 2 | board-name-MISMATCH (board says: Urban Sports Club) |
| Wunderman Thompson | greenhouse/wundermanthompson | 415 | board-name-MISMATCH (board says: VML) |
| a16z crypto | ashby/a16z-crypto | 1 | unverified |
| n8n | ashby/n8n | 80 | unverified |
