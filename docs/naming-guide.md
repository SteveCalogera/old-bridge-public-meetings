# Naming speakers: guide for Claude and helper agents

Read this before filling in `meetings/<meeting>/names.json`. It applies to every board. The board's member list is in `config/boards.json`. Known voices are in `config/voices.json`; its keys are the exact name strings already in use.

## What's in a meeting folder

- `names.json`: speaker number → name. `""` means NEEDS A NAME. Voice memory has already filled in the people it recognized.
- `speakers-to-name.md`: each unnamed speaker's longest paragraphs, plus the line spoken just before each one.
- `<title> - Transcript.md`: the full transcript, grouped by speaker, with timestamps.

## Steps

1. Fill every `""`. Edit the JSON and keep it valid.
   Evidence, from strongest to weakest:
   - a name spelled out for the record ("Smith, S-M-I-T-H"): use that spelling;
   - a self-introduction ("my name is", "John Smith on behalf of the applicant");
   - the roll call (the secretary or clerk reads a name, then that person answers);
   - the chair calling on someone;
   - a vote ("Mr. Izzo?" then "Yes.");
   - what the person talks about.

   Read the transcript around a speaker's timestamps when the helper file isn't enough.
2. Correct an existing entry only when it is clearly wrong. Example: a name cut off by the automatic "my name is" rule.
3. Rebuild with `./transcribe.sh --rename "meetings/<title>"`. Run `--learn` only after all names in the meeting are checked; when several helpers work in parallel, the coordinating session runs it once at the end.

## Name formats

**Keep the exact strings that already exist** in `config/voices.json` for known people, even when their title differs in another meeting or board. Mayor Debbie Walker, Councilman Erik DePalma (both on the Planning Board) and Township Planner (Veena) are examples. That keeps their voices linked.

| Who | Format | Example |
|---|---|---|
| Board member | `<Board> <Role> First Last` | `Zoning Board Chairman James Sullivan`, `Planning Board Member Tina Masella` |
| Board attorney, secretary, professional | `<Board> Attorney First Last` / `Role First Last` | `Planning Board Attorney Joseph Sordillo`, `Zoning Officer Daniel Holihan` |
| Township staff | `Role First Last`, or `Role (FirstName)` if only one name is said | `Township Planner (Veena)` |
| Applicant's lawyer or expert | `First Last, applicant's <role>` | `John Smith, applicant's attorney`, `Mary Jones, applicant's traffic engineer` |
| The applicant (person or company representative) | `First Last (applicant)` | `Juan Figueroa (applicant)` |
| Objector's lawyer or expert | `First Last, objector's <role>` | |
| Resident speaking or testifying from the public | `First Last (public comment)` | |
| Resident with no name given | `Public speaker N (name not stated)`, numbered in order of appearance within the meeting | |
| Honoree or outside presenter | `Name (honoree)` / `Name (guest)` | |
| A few words with no evidence | `Unidentified` | |

A short fragment of a known person that the tool split off (a "Yes." at their voting turn) gets that person's name.

Spell names the way they are said or spelled for the record. Where the transcript's spelling is a guess, keep it and mention it in your report. Never invent a surname.

## Planning and Zoning hearings

- The chair or secretary calls each application by its number and name, for example `#27-2023Z Vision Old Bridge LLC` or `#11-2025P 403 Ticetown, LLC`. The P/Z suffix marks the board.
- The board attorney swears in witnesses ("raise your right hand… state your name and spell your last name"). The spelled name is the authoritative spelling.
- The same professionals (applicants' attorneys, engineers, planners, traffic experts) appear across many hearings. Name them consistently every time.
- Board members vote by roll call at the end of each application.
- **Check every pre-filled name.** Voice memory learned mostly from Council meetings. At Planning and Zoning it has mislabelled residents as council members (Merwin and DeCaro speaking as residents) and applicants' professionals as "(public comment)". The automatic "my name is" rule makes them public commenters, so relabel them as "applicant's attorney", "applicant's engineer" and so on.
- Board consultants who are named only by first name or surname: `Planning Board Engineer (Ryan)`, `Planning Board Traffic Engineer (Mr. Tetreault)`.

### Planning Board strings (learned December 2026)

In 2024 Barbara Cannon chaired and Edward Lauer was vice chair: `Planning Board Chair Barbara Cannon`, `Planning Board Vice Chairman Edward Lauer`. From 2025 it is the other way round (strings below).


Planning Board Chairman Edward Lauer · Planning Board Vice Chair Barbara Cannon · Planning Board Member Daniel Renna / Joseph Pedi / Tina Masella / Keith McIsaac / Edward Ferrara / James Brennan / Gary Hagopian (mayor's designee; spelled Hagopian in the minutes) · Councilman Erik DePalma · Mayor Debbie Walker · Public Works Director (Casey) · Planning Board Attorney Joseph Sordillo (heard as "Cedillo"; substitutes: Board Attorney Pat Varga, Planning Board Attorney (Mr. DeFazio)) · Zoning Officer Daniel Holihan and Recording Secretary Maureen Porcelli (they call the roll) · Board Engineer Rakesh Darji · Planning Board Landscape Architect (Tim) · Township Planner (Veena)

In 2020 (learned December 2026): `Planning Board Chair Barbara Cannon`, `Planning Board Vice Chairman Dean Marucci` (also when presiding), `Board Secretary Dawn Borbely` (calls the roll; vice secretary in 2020, then secretary), members Edward Lauer, Daniel Renna, Martin Pinck, Ernest Schmitz, Joseph Pedi, Steve Mamakas (mayor's designee), Casey Lenning; `Planning Board Attorney Kelly Carey` to March 2020, then Joseph Sordillo. In 2021: `Planning Board Chairman Dean Marucci`, `Planning Board Vice Chair Barbara Cannon` (elected Jan 5, 2021), `Planning Board Member Kevin Garcia`; substitute attorneys William Robertson and Jeffrey Lehrer; traffic consultant Alex Meitzler at some hearings. Voice memory pre-fills Marucci as Chairman and Lauer as Vice Chairman for 2020: wrong.

In 2022 (learned December 2026): `Planning Board Chairman Dean Marucci`, `Planning Board Vice Chair Barbara Cannon` (also when presiding), `Planning Board Member Edward Lauer` (voice memory says Chairman: wrong for 2022), members Daniel Renna, Joseph Pedi, Steve Mamakas, Martin Pinck, alternates Tina Masella, Keith McIsaac, James Brennan; substitute `Planning Board Attorney William Robertson` (Jun 23). The township traffic consultant is `Board Traffic Engineer Bryan Proska` at both boards.

- Public Works Director (Casey) is Casey Lenning, the board's Secretary officer. Keep this string: it links his voice to Council meetings.
- Recurring applicants' professionals: Peter Clauser, Kenneth Pape, Frank Petrino, Larry Calley, Lawrence Sachs and Matthew Posada (attorneys); Allison Coffin (planner); Frank Miskovich and Justin Taylor (traffic engineers); Scott Turner and Josh Seewald (engineers); Michael Testa (architect). Use the `, applicant's <role>` form.

### Zoning Board strings (learned December 2026)

Zoning Board Chairman James Sullivan · Zoning Board Vice Chairman Louis Izzo · Zoning Board Member Rosanne Andrews / Dolores Gomez / Carmela Spinelli / Leon Scogno / Charles Mannino / Devinder Singh / Catherine Furnbach · Zoning Board Attorney Jerry Dasti (2025), Zoning Board Attorney Joseph Mackolin (heard as "McKeown", "Macklin"; minutes: "Mackoline"), Zoning Board Attorney Martin Buckley, Zoning Board Attorney Gregory McGuckin (Dasti firm) · Recording Secretary Maureen Porcelli · Planning Aide Emily Van Driel (calls the roll when Maureen is away) · Zoning Officer Daniel Holihan · Township Planner (Veena)

2020: `Zoning Board Vice Chairman Bruce Walker` (2012 to Dec 2020), `Township Engineer Nicole Shapiro`, `Board Traffic Engineer Deanna Drumm`. Two fire officials speak in 2020–2021, and voice memory labels both `Fire Marshal Thomas Hart`: go by the name the chair uses ("Mr. Garrity" or "Geraghty" is `Fire Marshal Thomas Gerity`, "Mr. Hart" is Hart). 2021 (learned December 2026): `Zoning Board Chairman James Sullivan`, `Zoning Board Vice Chairman John Dewhurst` (from Jan 7, 2021; Connor was board secretary that year but is labelled Member) (heard "Dewar"), members James Connor (Member until he became vice chairman in Jan 2022), Virginia Kilduff, Leon Scogno, Benjamin Stoner, Daniel Cyckowski, Rosanne Andrews, Doreen Chevalier; `Zoning Board Attorney Lawrence Sachs`; `Zoning Board Vice Secretary Kim Silverman` (calls the roll to Aug 2021, then retired), `Acting Zoning Board Vice Secretary Daniel Holihan` (Aug 5, 2021), `Assistant Township Planner Natalie Tse` (calls the roll from autumn 2021); `Township Engineer Jonathan Blank`; `Zoning Officer Damian Gil`; `Fire Marshal Thomas Hart`; `Board Traffic Engineer Alex Meitzler`.

In 2022 (learned December 2026): Zoning Board Chairman James Sullivan with members Benjamin Stoner, Rosanne Andrews, James Connor, Doreen Chevalier, Leon Scogno, Patricia Testaverde and alternate Daniel Cyckowski; `Zoning Board Vice Chairman James Connor` (elected January 6, 2022, per the minutes). Voice memory pre-fills Chevalier as vice chair: wrong for 2022. At the January 6, 2022 reorganization the board attorney was `Zoning Board Attorney Lawrence Sachs`. Board attorneys `Zoning Board Attorney Christopher Dasti` and `Zoning Board Attorney Brian Clancey` (minutes: Clancy; keep the existing string); Zoning Officer Damian Gil.

2025 members also included Zoning Board Member Doreen Chevalier, Zoning Board Member Benjamin Stoner and Zoning Board Member Patricia Testaverde. Doreen Chevalier also speaks at Council as a resident: `Doreen Chevalier (public comment)` there and after she left the board.

- **Consultants who serve both boards get a board-neutral name**, so one voice keeps one label: Board Attorney Pat Varga (the regular Zoning attorney), Board Engineer Rakesh Darji, Board Engineer Ryan McCarthy, Board Traffic Engineer Paul Desi, Board Traffic Engineer Bernard Tetreault, Board Planner Pat VanBernum (minutes: "my name is Pat VanBernum"; heard as "Van Buren", "Van Burnham").
- The township's minutes in `boards/zoning-board/<year>/` list who attended, who moved and seconded each motion, the board attorney and each applicant's attorney. Use them to confirm names.
- Chevalier and Andrews are easy to swap in 2025 (and Chevalier was once labelled Izzo). A member who says "Chevalier will move it" is usually Chevalier; check with the voice check.
- Gomez and Spinelli are easy to swap. Check each against the voice library (centroid similarity), not only seating order.
- Voice memory mislabels Izzo as "Planning Board Member Gary Agopian", and board members as "Christine Nazzaro-Cofone, applicant's planner" or "Township Clerk (Kate)". Check every pre-fill. In 2025 it also wrongly pre-filled the board attorney (Jerry Dasti) as "Brian Chukaski, applicant's attorney" or "Calisto Bertin, applicant's engineer", and applicants as Council members ("Councilman David Merwin" for applicant David Merwin, "Councilman Anthony Paskitti", "Councilwoman Jill DeCaro").

## Council

- Jill DeCaro was on the council in 2025. In 2026 she speaks as a resident, so use `Former Councilwoman Jill DeCaro (public comment)` there.
- `Township Attorney (Mark)` (Mark Roselli) is the regular attorney. `Assistant Township Attorney (Ken)` (Kenneth Lozier) is a stand-in.
- 2023 titles: `Mayor Owen Henry` (until Dec 31, 2023; later `State Senator Owen Henry (guest)`), `Council Vice President Debbie Walker`, `Councilwoman Dr. Anita Greenberg-Belli`, `Business Administrator Himanshu Shah`, `Senior Center Director Anna Feltz` (later `Business Administrator (Anna)`), `Acting Police Chief Donald Fritz`. Members of other boards speaking at Council are `(public comment)`.
- 2021 (learned December 2026): `Council President Mary Rita Sohor`, `Council Vice President Debbie Walker` (the 2021 minutes don't name a vice president; she held it in 2020 and 2022), `Councilwoman Edina Brown` and `Councilman David Merwin` (both left at the end of 2021), `Councilman Mark Razzoli`, plus DePalma, Greenberg-Belli, Murphy, Paskitti. Clerk `Township Clerk (Gabriela)` (Gabriella Siboni) from October 2020; `Township Clerk Stella Ward` before that. The same nine members sat all of 2020 (Walker vice president from Jan 1, 2020). Clerk Stella Ward retired Sept 30, 2020. Township Attorney (Mark) through June 2020, `Assistant Township Attorney (Ken)` (Ken Lozier) at some mid-2020 meetings. Voice memory tends to mislabel 2020 voices as `Mayor Debbie Walker` and `Planning Board Chair Barbara Cannon` (really Stella Ward): check those pre-fills. 2020–2021 meetings were often on Zoom, and the speaker grouping can merge several voices into one number; when a number covers several people, re-split it with `.venv/bin/python -I scripts/resplit.py "meetings/<title>" <number> [<number>...]`, then name the new numbers, rather than labelling it Unidentified.
- 2022 (learned December 2026): nine members, with Sohor as president and Walker as vice president all year: `Council President Mary Rita Sohor`, `Council Vice President Debbie Walker` (voice memory says "Mayor Debbie Walker": wrong before 2024), `Councilwoman Dr. Anita Greenberg-Belli` (not vice president in 2022), `Councilwoman Jill DeCaro`, Councilmen Erik DePalma, Kiran Desai, Kevin Garcia, John Murphy, Anthony Paskitti. Police: `Acting Police Chief Scott Gumprecht` (minutes' spelling; until about Sept 2022), then Acting Police Chief Donald Fritz; `Police Sergeant (Mataconis)` runs the traffic unit. Sworn-in or promoted officers are `(honoree)`: voice memory labels Thomas Montagna "Police Chief Montagna", but in 2022 he was being promoted. `Township Auditor Bob Allison` presents the budget and audit. The EMS director introduced herself as Lisa Giuliano in 2022 (`EMS Director Lisa Giuliano`); voice memory calls her "EMS Director Lisa O'Brien" (2026). Patricia Testaverde spoke at Council as a resident in 2022. Early 2022 clerks: `Township Clerk (Gabriela)` through the January 4, 2022 reorganization; then Recording Secretary Maureen Porcelli was acting clerk (keep `Recording Secretary Maureen Porcelli` so her voice stays linked) until `Township Clerk (Kate)` started.

## Recurring residents: use these spellings

Steve Calogera · Joe Milo Russo · Nina Jochnowitz · Richard Pucciarelli · Barbara D'Amico · Doreen Chevalier · Lisa Pascarello · Theresa Burns · Paul Moravec · Catherine Whitley · Ruth · Enrique Mercado

Some residents also sit on a board. Rosanne Andrews, Dolores Gomez and Carmela Spinelli are Zoning Board members. Label them by the role they're speaking in at that meeting.

## Report back (short)

For each meeting:
- how many speakers you named;
- new officials, board members or professionals, with their exact string and the evidence;
- spellings you're unsure of;
- speakers that seem to be two people merged together.
