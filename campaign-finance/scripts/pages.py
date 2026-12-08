"""Write officials.md and firms.md from the public CSVs (run after build_public.py)."""
import csv, collections, re, urllib.parse
D = 'public/campaign-finance'
def rd(n): return list(csv.DictReader(open(f'{D}/{n}', encoding='utf-8')))
def m(x):
    try: return f"${float(x or 0):,.2f}"
    except ValueError: return x
com, gifts, exp, made, fil = rd('committees.csv'), rd('contributions.csv'), rd('expenditures.csv'), rd('gifts-by-officials.csv'), rd('filings.csv')
fg, fw = rd('firm-gifts.csv'), rd('firm-township-work.csv')
cands = rd('candidates.csv')
def link(text, url): return f'[{text}]({url})' if url else text
def rel(p): return '../' + urllib.parse.quote(p) if p else ''

# ---------- officials.md ----------
sitting = ['Debbie Walker','Mary Rita Sohor','Anita Greenberg-Belli','Erik DePalma','David Merwin','Darin Accettulli','Kiran Desai','Mark Razzoli','Anthony (Tony) Paskitti','Carl Von Stetten',
         "Kristina Mazzone","Jennifer D'Antuono","Richard Dunn","Marjorie Jodrey","Brooke Richards-Patterson","Jay Slade","Kiran Venkatesan"]
# former officials and losing candidates for mayor and council (candidates.csv), by the year they first ran
ran = collections.defaultdict(list)
for c in cands: ran[c['who']].append(c)
def surname(n): return re.sub(r'\s+(Sr\.?|Jr\.?|II|III|IV)$', '', n).split()[-1].replace('(Gualtieri-)', '')
former = sorted(ran, key=lambda n: (min(c['year'] for c in ran[n]), surname(n)))
order = sitting + former + ['Old Bridge Republican municipal committee', 'Old Bridge Democratic municipal committee']
SLATE_SPELLING = {'MacGwyre': 'MacGwyer'}   # the 2023 slate committee spells her name MacGwyer
def belongs(who, name):
    if name in who: return True
    if 'slate' not in who or name.startswith('Old Bridge'): return False
    sn = surname(name); sn = SLATE_SPELLING.get(sn, sn)
    return bool(re.search(r'[(, -]' + re.escape(sn) + r'\b', who))
def ran_line(name):
    by = collections.defaultdict(list)
    for c in ran[name]:
        if c['year'] not in by[c['office']]: by[c['office']].append(c['year'])
    return '; '.join(f"{o} ({', '.join(y)})" for o, y in by.items())
L = ['# Campaign finance by official and party committee', '',
     'One section per sitting official (December 2026), then per former official and losing candidate for mayor or council (2016–2026), then per Old Bridge municipal party committee: their ELEC committees, the biggest itemized donors, the biggest payees, and gifts they made. Totals are sums of the itemized rows in this folder, not official totals: see the cautions in [README.md](README.md). Slate committees are listed under each member covered here; their money was raised for the whole slate. Each candidate\'s offices, years and results are in [candidates.csv](candidates.csv).', '']
for name in order:
    cs = [c for c in com if belongs(c['who'], name)]
    if name == former[0]: L += ['# Former officials and other candidates', '', 'Everyone who ran for Old Bridge mayor or council from 2016 to 2026 and does not hold a seat now, in the order they first ran. Their offices and years are under each name; the results, with sources, are in [candidates.csv](candidates.csv).', '']
    if name == 'Old Bridge Republican municipal committee': L += ['# Party committees', '']
    if not cs and name in ran: L += [f'## {name}', '', f'Ran for: {ran_line(name)}.', '', f"ELEC lists {'; '.join(sorted({c['elec_committees'] for c in ran[name]}))}, but no filings or itemized gifts were found for it.", '']
    if not cs: continue
    names = {c['committee_as_filed'] for c in cs}
    g = [x for x in gifts if x['recipient_committee_as_filed'] in names]
    e = [x for x in exp if x['committee_as_filed'] in names and x['latest_version'] != 'no (amended later)']
    L += [f'## {name}', ''] + ([f'Ran for: {ran_line(name)}.', ''] if name in ran else []) + ['| ELEC committee | Filings | First | Last | Itemized gifts | Total | Expenses listed (latest versions) |', '|---|---|---|---|---|---|---|']
    for c in cs:
        L.append(f"| {c['committee_as_filed']} | {c['filings']} | {c['first_filing']} | {c['last_filing']} | {c['itemized_contributions']} | {m(c['itemized_contributions_total'])} | {m(c['expenditures_listed_total'])} |")
    L.append('')
    if g:
        t = collections.defaultdict(lambda: [0.0, 0, set()])
        for x in g: k = x['donor_as_filed']; t[k][0] += float(x['amount'] or 0); t[k][1] += 1; t[k][2].add(x['election'])
        top = sorted(t.items(), key=lambda kv: -kv[1][0])[:10]
        L += ['Largest itemized donors (all years, all the committees above):', '', '| Donor as filed | Total | Gifts | Elections |', '|---|---|---|---|']
        L += [f"| {k} | {m(v[0])} | {v[1]} | {', '.join(sorted(v[2]))} |" for k, v in top]; L.append('')
    if e:
        t = collections.defaultdict(lambda: [0.0, 0])
        for x in e: t[x['payee_as_filed']][0] += float(x['amount']); t[x['payee_as_filed']][1] += 1
        top = sorted(t.items(), key=lambda kv: -kv[1][0])[:10]
        L += ['Largest payees (reports filed January 2021 on; ELEC has no documents posted for earlier reports):', '', '| Payee as filed | Total | Payments |', '|---|---|---|']
        L += [f"| {k} | {m(v[0])} | {v[1]} |" for k, v in top]; L.append('')
    mm = [x for x in made if x['official'] == name or x['official'].endswith(name)]
    if mm:
        L += [f'Gifts this person made that ELEC lists under their name ({len(mm)}; matched by name and town, see README):', '', '| Date | Amount | To | Election | ELEC |', '|---|---|---|---|---|']
        L += [f"| {x['date']} | {m(x['amount'])} | {x['recipient_committee_as_filed']} | {x['election']} | {link('record', x['elec_record'])} |" for x in mm]; L.append('')
open(f'{D}/officials.md', 'w').write('\n'.join(L) + '\n')

# ---------- firms.md ----------
F = ['# Firms that gave campaign money and also got township work', '',
     'Every firm in this folder that is tied to an itemized gift to an Old Bridge candidate or party committee **and** appears in the township\'s own records as hired, appointed or put on a qualified list (Council, Planning Board, Zoning Board, Redevelopment Agency and other boards; Council minutes 2020 on, board reorganizations 2016 on).',
     '', '**Read this first.** A gift and a contract together show nothing improper on their own. Many awards go through the "fair and open" process, which the pay-to-play law treats differently; gifts tied to a firm through an employee are the employee\'s gifts, not the firm\'s; and "amount not to exceed" is a cap, not what was paid. Check each line against the linked ELEC record and minutes page.', '']
firms = sorted({x['firm_id'] for x in fw}, key=lambda f: -sum(float(x['amount'] or 0) for x in fg if x['firm_id'] == f))
F += ['| Firm | Gifts tied to it | Total | Township records naming it |', '|---|---|---|---|']
for f in firms:
    g = [x for x in fg if x['firm_id'] == f]; w = [x for x in fw if x['firm_id'] == f]
    F.append(f"| [{g[0]['firm']}](#{f}) | {len(g)} | {m(sum(float(x['amount'] or 0) for x in g))} | {len(w)} |")
F.append('')
for f in firms:
    g = [x for x in fg if x['firm_id'] == f]; w = [x for x in fw if x['firm_id'] == f]
    F += [f'<a id="{f}"></a>', f"## {g[0]['firm']}", '', 'Gifts:', '', '| Date | Amount | Donor as filed | How tied to the firm | To | Election | ELEC |', '|---|---|---|---|---|---|---|']
    F += [f"| {x['date']} | {m(x['amount'])} | {x['donor_as_filed']} | {x['tied_to_firm_by']} | {x['who']} | {x['election']} | {link('record', x['elec_record'])} |" for x in g]
    F += ['', 'In the township\'s records:', '', '| Date | Body | Role | Process as written | Not to exceed | Resolution | Record |', '|---|---|---|---|---|---|---|']
    for x in w:
        rec = link(f"p. {x['page']}", x['page_link']) if x['page_link'] else ''
        doc = f" ({link('text', rel(x['source_doc']))})" if x['source_doc'].startswith('boards/') else ''
        F.append(f"| {x['date']} | {x['body']} | {x['role']} | {x['process_as_written']} | {m(x['amount_not_to_exceed']) if x['amount_not_to_exceed'] else ''} | {x['resolution_no']} | {rec}{doc} |")
    F.append('')
open(f'{D}/firms.md', 'w').write('\n'.join(F) + '\n')
print('officials.md', len(L), 'firms.md', len(F), 'firms', len(firms))
