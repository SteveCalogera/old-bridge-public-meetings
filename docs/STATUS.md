# Where every workstream stands

As of **8 December 2026, about 9:20 AM Eastern**; transcription table updated 10 December 2026 (2022 added for all three boards). Rebuilt from this repository's history and from the project folder on Steve's Mac (read only, nothing changed). The old chats were not readable, so anything only they would know is listed under "Can't tell from the files".

All work so far was committed straight to `main` from the Mac. There are no pull requests or other branches on GitHub. One unpublished branch exists only on the Mac (see Meetings library).

## 1. Transcription (Council, Planning, Zoning)

**Done and published**

| Board | Years with transcripts | Last commit |
|---|---|---|
| Township Council | 2022, 2023, 2024, 2025, 2026 (97 meetings) | 2022: 10 Dec |
| Planning Board | 2022, 2023, 2024, 2025, 2026 (55 meetings) | 2022: 10 Dec |
| Zoning Board | 2022, 2023, 2024, 2025, 2026 (95 meetings) | 2022: 10 Dec |

**In progress: Zoning Board 2023 (22 meetings)**

- The batch started 7 Dec at 6:50 PM and is **still running** on the Mac. 16 of 22 are transcribed; #17 (March 16, 2023) started at 9:10 AM today. Five more after it.
- It stalled overnight: the May 4 meeting took 10 PM to 8:51 AM, most likely the Mac sleeping. At normal speed the rest should finish today if the Mac stays awake and plugged in.
- Each finished meeting still has unnamed "Speaker N" labels. Nothing for 2023 Zoning is committed yet.

**Next steps (process.md steps 4 and 5)**: when the batch finishes, check `batch.log` for FAILED meetings, name the remaining speakers, then publish and commit "Zoning Board: all 22 meetings of 2023 named and published". That completes 2023–2026 for all three boards.

## 2. Official records ("Meeting Minutes")

**Done**: 1,767 minutes, agendas and Summaries of Action from oldbridge.com, 2016 on, for 11 boards (commit 9edc6af, 4 Dec). Council roll calls 2020–2026 in `boards/council/votes.md` (2,357). Planning and Zoning application indexes. `config/records-inventory.csv` lists the 4,022 documents found on the site.

**Waiting**: four records requests for minutes that aren't online (Council 2016–2019 and executive sessions; Planning 2016–2020; Zoning 2016–2021; three smaller boards). The private gaps list says the first three were filed with answers due **about 15 December**; whether the fourth (smaller boards) was filed is marked "check with Steve".

**Next step**: when the answers arrive, add them with `scripts/records.py`.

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
