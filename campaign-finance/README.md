# Old Bridge campaign finance

Money raised and spent by Old Bridge's elected officials and the two Old Bridge party committees, 2016 to 2026, from the reports they file with the **New Jersey Election Law Enforcement Commission (ELEC)**, plus the pay-to-play reports that businesses file with ELEC about their contracts with Old Bridge public bodies. Built December 2026.

Everything here is a public record. **This public copy leaves out** every street address (donors, payees, candidates, treasurers) and the bank details in the reports; it keeps the town and state ELEC lists. Donors and payees are named as they appear in the filing. The report PDFs themselves are not included (they print home addresses): each filing carries its ELEC document number instead.

**Start with** [officials.md](officials.md) (each official's committees, biggest donors and payees) or [firms.md](firms.md) (firms that gave money and also appear in township hiring records).

## The files

| File | Rows | What it is |
|---|---|---|
| `committees.csv` | 30 | Every ELEC committee covered: the name as filed, whose committee it is, number of filings, first and last filing, itemized gifts and their total, and the total of the expenses listed. |
| `filings.csv` | 759 | Every report those committees filed: date, election, form, period, amendment number, money received and spent on that report, opening and closing balance (from the report itself), how many expenses it lists, and the ELEC document number. 252 filings from 2015–2020 have no document posted on ELEC, so only ELEC's totals are known for them. |
| `contributions.csv` | 843 | Every itemized gift ELEC lists to those committees: date, amount, donor as filed, donor type, kind (money, in-kind, loan), employer, occupation, donor's town, the committee, the election, and the link to the ELEC record. `firm_id` and `tied_to_firm_by` say when the gift is tied to a firm in `firms.md`, and how. |
| `expenditures.csv` | 1,244 | Every expense itemized in the 137 reports with a document posted (filed January 2021 to July 2026): date, amount, payee as filed with town and state, purpose as filed, type (operating expense, contribution to another candidate or committee, spending on behalf of one), check number, the report it came from, and whether that report was later amended. |
| `gifts-by-officials.csv` | 66 | Gifts that ELEC lists under an official's own name to other committees, found by searching ELEC's contributor index by name and town. |
| `firms.md`, `firm-gifts.csv`, `firm-township-work.csv` | 16 firms; 209 gifts; 334 records | Firms tied to a gift **and** named in the township's records as appointed, hired or put on a qualified list. The township rows come from the Council's minutes (2020 on) and the boards' reorganization records (2016 on) in `boards/`, each with the page link. `firm-gifts.csv` lists every gift tied to any firm, including the 72 firms with no township work found. |
| `pay-to-play-contracts.csv` | 1,680 | From ELEC's yearly pay-to-play files (Form BE, 2011–2025): every contract a business reported with an Old Bridge public body (township, MUA, Board of Education, Redevelopment Agency, Housing Authority, library, fire districts). Only businesses with $50,000 or more a year in public contracts must file. `old_bridge_body` says whether the body is named as Old Bridge's or only located in Old Bridge (the Middlesex County Municipal Joint Insurance Fund, for example, serves many towns). |
| `pay-to-play-contributions.csv` | 140 | Political gifts that those filers reported to recipients that look like Old Bridge candidates or committees, past and present (`old_bridge_recipient` = "likely": matched by name). |

Supporting material: `scripts/` holds the scripts that made these files (`parse_md.py` and `parse_pdf.py` read the ELEC pulls and report PDFs, `build_public.py` writes the CSVs, `pages.py` the two pages). They need the raw ELEC pulls, which aren't in the repository, so they document how the files were made rather than run as they are.

## Who is covered

- **Mayor and Council** (as seated 1 January 2026): Debbie Walker, Mary Rita Sohor, Anita Greenberg-Belli, Erik DePalma, David Merwin, Darin Accettulli, Kiran Desai, Mark Razzoli, Tony Paskitti, Carl Von Stetten. All their ELEC committees since 2016, including the slates they ran on: the 2019 and 2023 Democratic slates (Merwin) and the 2025 Republican slate (Razzoli). Slate money was raised for every candidate on the slate.
- **Board of Education** members as of December 2026 who have ELEC committees: Kristina Mazzone, Jennifer D'Antuono, Richard Dunn, Marjorie Jodrey, Brooke Richards-Patterson, Jay Slade, Kiran Venkatesan. School board races are nonpartisan and most file only short forms.
- **The two Old Bridge municipal party committees.** ELEC files them as "OLD BRIDGE REPUBLICAN COUNTY CMTE" and "OLD BRIDGE DEMOCRATIC COUNTY CMTE"; they are Old Bridge's municipal committees, not the Middlesex County organizations.

**Not covered yet:** former officials and candidates who lost and don't hold a seat now (for example former Mayor Owen Henry); Planning Board, Zoning Board, MUA and Redevelopment Agency members (none has its own committee since 2016, and gifts found under their names couldn't be confirmed as theirs); county committees and PACs; gifts by Old Bridge firms to officials in other towns.

## How to read it

- **Itemized means listed by name.** The reports list gifts by name only above a threshold printed on the form: over $300 on reports filed through July 2023, over $200 from September 2023 on. Smaller gifts appear only as a total. Expenses are all itemized.
- **Amendments repeat.** An amended report restates the report it corrects. To total spending, use only rows with `latest_version` = "yes" (or blank, for forms that are never amended). The totals in `committees.csv` and `officials.md` already do this.
- **Use ELEC's cumulative figures for official totals.** The sums in this folder add up itemized rows; they will differ from a campaign's own "cumulative to date" totals because of unitemized gifts, in-kind help, refunds and loans.
- **Names are spelled the way the filer typed them.** The same donor can appear several ways ("Greenberg-Belli", "Greenberg Belli"; "Walker, Eleanor" for the mayor). Search by surname, and try the spellings in `config/aliases.md`.
- **Gifts by officials are matched by name and town.** A same-name person could be someone else; the ELEC link shows the full record. Gifts found under a Board of Education member's or Planning Board member's name that couldn't be confirmed are left out.
- **Firms.** A gift is tied to a firm when the firm is the donor, or when an individual lists the firm as employer (`tied_to_firm_by` says which). An employee's gift is the employee's, not the firm's, under the pay-to-play law. Township amounts are "not to exceed" caps, not payments.
- **Nothing here is a finding of wrongdoing.** Giving to a campaign is legal and public. Whether a pay-to-play limit applied depends on the year, the contract's size and how it was awarded.

## Checking a figure

Every gift links to its ELEC record. For a report, search ELEC's site (njelecefilesearch.com, "Search Candidate or Committee Filing Reports") for the committee and open the document number given here. The expense figures were read from the reports' text and checked: for all 137 reports, the expenses listed here add up to the report's own Table II totals to the cent. Ten older filings are scanned paper forms whose items weren't read (`filings.csv` says which).

## Connecting to meetings and votes

- **Officials' votes:** `boards/council/votes.md` lists every Council roll call; `boards/council/votes.csv` has one row per member per vote.
- **What a donor or firm said at a meeting:** search the transcripts and records by surname or firm name: `python scripts/search.py "Alaimo"` and `python scripts/search.py "Alaimo" --records`. A same name at a meeting isn't proof it's the same person.
- **Contracts and appointments:** `firm-township-work.csv` links each row to the page of the minutes; the pay-to-play files add contracts the minutes don't show (MUA, Board of Education, fire districts).

## Sources

| Source | Used for | Retrieved |
|---|---|---|
| ELEC campaign finance search, njelecefilesearch.com (contribution search and candidate/committee filing reports) | committees, filings, contributions, report documents | 4 December 2026 |
| ELEC pay-to-play downloads, elec.nj.gov/pay2play (yearly Business Entity, Contracts and Contributions files, 2011–2025) | `pay-to-play-*.csv` | downloaded by hand 5 December 2026 |
| `boards/` (township minutes, Summaries of Action) | `firm-township-work.csv` | already in the library |
