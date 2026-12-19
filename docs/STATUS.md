# Where every workstream stands

As of **8 December 2026, about 9:20 AM Eastern**; transcription and records sections updated 19 December 2026 (2020 and 2021 added for all three boards; gaps 2020–2026 filled; records of the Board of Education, MUA and Fire Districts 2 and 3 added). Rebuilt from this repository's history and from the project folder on Steve's Mac (read only, nothing changed). The old chats were not readable, so anything only they would know is listed under "Can't tell from the files".

All work so far was committed straight to `main` from the Mac. There are no pull requests or other branches on GitHub. One unpublished branch exists only on the Mac (see Meetings library).

## 1. Transcription (Council, Planning, Zoning)

**Done and published**

| Board | Years with transcripts | Last commit |
|---|---|---|
| Township Council | 2020 to 2026 (134 meetings) | gaps filled: 19 Dec |
| Planning Board | 2020 to 2026 (85 meetings) | gaps filled: 19 Dec |
| Zoning Board | 2020 to 2026 (130 meetings) | gaps filled: 19 Dec |

Many 2020–2022 Zoom videos have no date in their YouTube title. They are dated in `config/video-dates.tsv`, which also lists second uploads that are skipped. Five early-2022 Planning and Zoning meetings missed the first time were added with 2020–2021. On 16–19 December the last 9 missing 2020–2026 videos on the township channel were added. These meetings have no video on the channel: Council 9 September 2020 (special) and 25 January 2022, Planning 22 September 2022, Zoning 20 February and 5 November 2020. The Library Board's 41 videos are set aside by Steve's choice.

**Next**: earlier years (2019 and before) only if Steve asks; new meetings as they are posted.

## 2. Official records ("Meeting Minutes")

**Done**: 1,815 minutes, agendas and Summaries of Action from oldbridge.com, 2016 on, for 11 boards (first batch commit 9edc6af, 4 Dec; 33 more found 16 Dec in the site's per-meeting folders). Council roll calls 2020–2026 in `boards/council/votes.md` (2,377; unclear ones marked "Check"). Planning and Zoning application indexes. `config/records-inventory.csv` lists the 4,039 documents found on the site.

**Re-read 16 Dec**: the text reader had cut off the bottom of sideways-scanned pages (about 75 documents, mostly Zoning and Library Board minutes) and skipped some lines. `scripts/ocr_pdf.swift` was fixed and all 266 scanned documents were read again (`scripts/records.py reread`). That recovered 25 Council votes and corrected about 25.

**Full site check 19 Dec**: every folder on oldbridge.com was listed (1,637 folders, 9,312 files). Eleven meeting documents for 2020 on were new and were added (Council minutes 20 Oct 2026 and agenda 15 Dec 2026; Zoning minutes 5 Nov and 3 Dec 2026 and Summary of Action 17 Dec 2026; Library, Open Space, Environmental Commission and Redevelopment Agency items). `config/records-inventory.csv` now lists 4,068 documents. Archived copies of the township's old agenda site (agendapublic.oldbridge.com, saved only in 2019) and old web pages held nothing new for 2020 on. The site's Planning and Zoning application folders (about 3,300 files from 2021 on: applications, plans and expert reports, filed by meeting) were listed but not added: they name private applicants and addresses.

**Still not online** (2020–2026, Council, Planning, Zoning): Council minutes 17 Nov 2025 and 19 May, 10 Nov, 1 Dec 2026; Council agendas for all of 2020 and a few later dates; Planning minutes for all of 2020 and a few later dates; Zoning minutes January 2020 to August 2021 and a few later dates; six Zoning Summaries of Action.

**Waiting** (the township asked for more time, per Steve on 16 Dec): four records requests for minutes that aren't online (Council 2016–2019 and executive sessions; Planning 2016–2020; Zoning 2016–2021; three smaller boards). The private gaps list says the first three were filed with answers due **about 15 December**; whether the fourth (smaller boards) was filed is marked "check with Steve".

**Next step**: when the answers arrive, add them with `scripts/records.py`.

## 2b. Other public bodies (added 19 Dec)

These are separate public bodies with their own websites, not part of the township government. Their records from 2020 on were copied into `boards/` like the township's (`scripts/records.py`; board pages say whose record each is).

| Body | Folder | Documents | Source | Notes |
|---|---|---|---|---|
| Board of Education | `boards/board-of-education/` | 159 minutes (regular, agenda session, organization, special) | oldbridgeadmin.org, Board Minutes 2020–2026 | Past agendas aren't posted (the minutes carry them). Monthly "schedules and attachments" (bill lists) and Board Briefs not added. Meeting videos: about 198 on the district's YouTube channel, 2020 on; their transcription is handled in a separate thread. |
| Municipal Utilities Authority | `boards/municipal-utilities-authority/` | 132 minutes and agendas | obmua.com (minutes page, plus files in the site's media library for 2020–2021) | Resolutions not added. The file posted as 15 Nov 2021 minutes is the 22 Sep 2021 minutes, so 15 Nov 2021 is missing. |
| Fire District 3 | `boards/fire-district-3/` | 129 minutes and agendas | obfd3.com | Minutes don't print their own date: dates come from the district's file names. One clear misnaming fixed (July 2020). Its agendas are posted as blank minutes forms (blanks for times, names and votes). |
| Fire District 2 | `boards/fire-district-2/` | 112 minutes and agendas | njfiredistricts.org/oldbridgefiredistrict2 (documents list) | Files come only from the site's list page, so links open the list, not the file. Two 2022 agendas and a few others didn't download. |
| Fire Districts 1 and 4 | none | none | lhfdcommissioners.org, obfd4.org | Both sites ask automated tools to stay out of their documents, so nothing was copied. They'd have to be saved by hand or requested. |

Dates were checked against the dates printed in each document; the misnamed ones are listed in `config/records-dates.tsv`.

## 3. Land (`land/`)

**Done** (commit 3dfcaae, 4 Dec): all 21,398 lots, 25,374 building permits, 581 Planning and Zoning applications by lot, redevelopment and PILOT instruments, tax-list history 2016–2025.

**Open**: owner names and older assessment history need a free Rutgers MOD-IV account. On 4 Dec Steve agreed to create it himself; not known whether he has.

## 4. Civic web (survey plan and Sprints 1–5)

The plan (private, on the Mac: `research_notes/civic-web-sources-plan.html`) has six sprints. Its own status line, dated 5 Dec, says **Sprints 1 to 5 are done**.

| Sprint | What | State |
|---|---|---|
| 1 | Who's who register, professional appointments 2016–2026, joined to campaign donations | Done |
| 2 | Money documents: budgets, audits, debt statements, bill lists, Redevelopment Agency and MUA records, bid portal | Done (collected and read) |
| 3 | Land spine | Done, published as `land/` |
| 4 | Profile pages (site) | Built 4 Dec, **taken down 5 Dec** by Steve's choice ("data collection phase"); `civic-web/` removed from GitHub in commit 45c94c2 and GitHub Pages turned off. Builder kept on the Mac |
| 5 | Wider sources: campaign data for board members, pay-to-play filings, disclosure statements, school board, fire districts, county, lawsuits | Done; Steve's hand downloads read in 5 Dec |
| 6 | Close the gaps | **Not started** |

All civic-web data stays in `private/` on the Mac, outside this public repository. The running to-do list is `private/civic-web/gaps.md`.

**Open items from the gaps list**

- **Ten money records requests are drafted and "ready for Steve to file"** (vendor payments, bill lists from 2021, payroll, qualified-firm lists, PILOTs, settlements, tax appeals, audit corrective plans, fire districts, Redevelopment Agency consultant lists). Not known whether any were filed.
- By-hand downloads still wanted: disclosure statements for 9 priority officials and for earlier years; Fire District 4 PDFs; six kinds of Middlesex County records.
- Before the public edition of the site goes back up: add known business names to the private-applicant check, and Steve clicks through it once.
- Useful additions noted but not built: a vote reader for Planning and Zoning decisions, and vendor pages for large payees.

## 5. Meetings library extras

- **Meeting-research skill, search tool, NotebookLM export and both beginner guides**: done (3–4 Dec).
- **Public-comment clips** (`scripts/clip.py`): working; last change 4 Dec.
- **Local news index**: built on 4 Dec but **parked** on a branch (`news-archive-parked`) that exists only on the Mac and was never pushed. Whether to bring it back is undecided.

## Can't tell from the files (only Steve or the old chats would know)

1. Which records requests were actually filed, and when (the four minutes letters and the ten money letters).
2. Whether Steve created the Rutgers MOD-IV account.
3. Why the news index was parked, and whether it should come back.
4. When, or whether, the civic-web site should go back up, and what "data collection phase" needs before it does.
5. What comes after Zoning 2023 for transcription (2022 and earlier, or other boards on YouTube). No plan for it is written down.
6. Anything discussed in the "Meeting Minutes" or "Master" chats that never reached a file.
