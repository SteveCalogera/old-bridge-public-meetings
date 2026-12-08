"""Build the public campaign-finance/ folder from the private ELEC pulls.
Run from private/campaign-finance-build/: python3 -I build_public.py [--names elec|businesses]
  --names elec        donors and payees named as filed with ELEC (default)
  --names businesses  private individuals shown as "(private individual)"
Inputs (private, not in the repository): out/md-filings.csv, out/md-gifts.csv (parse_md.py),
out/report-summaries.csv, out/expenditures.csv (parse_pdf.py), new-candidates/filings.csv,
new-candidates/contributions.csv, new-candidates/candidates.csv (former officials and losing candidates,
collected 8 December 2026), ../civic-web/donations.csv,
../civic-web/appointments.csv, ../civic-web/firms.csv, ../civic-web/wider/elec/be-*.csv."""
import csv, re, sys, os, collections
NAMES = sys.argv[sys.argv.index('--names')+1] if '--names' in sys.argv else 'elec'
OUT = 'public/campaign-finance'; os.makedirs(OUT, exist_ok=True)
def rd(p): return list(csv.DictReader(open(p, encoding='utf-8')))
OFFICE = re.compile(r'\b\d+ [A-Z][a-z]+(?: [A-Z][a-z]+)* (?:Drive|Street|Avenue|Road|Lane|Boulevard)(?: Ste\.? ?\d+)?(?: [A-Z][a-z]+)*,? (?:NJ|NY|PA)\b')
def scrub(v, quote=False):
    """Every text field: no street address, ZIP code or P.O. box. Quotes from the minutes keep their words except a full address."""
    v = OFFICE.sub('[address removed]', v) if quote else noaddr(v)
    v = re.sub(r'\b([A-Z]{2}),?\s+\d{5}(?:-\d{4})?\b', r'\1', v)
    return re.sub(r'\bP\.?\s?O\.?\s*BOX\s*\d+\s*', '', v, flags=re.I)
def wr(name, rows, keys):
    quote = name in ('firm-township-work.csv', 'pay-to-play-contracts.csv')   # quotes from the minutes and contract descriptions ("Annual Road Resurfacing")
    rows = [{k: scrub(v, quote) if isinstance(v, str) and not v.startswith('http') else v for k, v in r.items()} for r in rows]
    with open(f'{OUT}/{name}', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, keys, extrasaction='ignore'); w.writeheader(); w.writerows(rows)
    print(name, len(rows))
def num(s):
    s = (s or '').replace('$', '').replace(',', '').strip()
    try: return float(s)
    except ValueError: return ''
def iso(d):
    m = re.match(r'(\d\d)/(\d\d)/(\d{4})$', d or '')
    return f'{m.group(3)}-{m.group(1)}-{m.group(2)}' if m else d
ADDR = re.compile(r'\b\d+\s+[A-Z0-9 .]+\b(STREET|ST|AVE|AVENUE|ROAD|RD|DRIVE|DR|LANE|LN|BLVD|COURT|CT|PLACE|PL|TERRACE|TER|HWY|HIGHWAY|PKWY|CIRCLE|CIR|TRAIL|TRL|WAY)\b', re.I)
def noaddr(s): return ADDR.sub('[address removed]', s or '')

# ---- who is who (seat and party as of December 2026, from the overview tables) ----
OFFICIALS = {}
txt = open('../Old Bridge campaign finance - all records.md', encoding='utf-8').read()
for line in txt.split('\n')[:60]:
    c = [x.strip() for x in line.strip().strip('|').split('|')]
    if len(c) > 3 and re.match(r'(Mayor|Council|Councilman|School Board)', c[0]):
        OFFICIALS[c[0]] = {'seat': c[1], 'party': c[2] if c[0].startswith(('Mayor','Council')) else 'nonpartisan race'}
def short(subject):
    s = re.sub(r'^(Mayor|Council President|Council Vice President|Councilman|School Board (Member|President|Vice President))\s+', '', subject)
    return s.replace('Dr. ', '')

# ---- filings ----
summ = {r['elec_doc_id']: r for r in rd('out/report-summaries.csv')}
fil = {}; committee_people = collections.defaultdict(set)
def add_filing(r, who):
    if not r['ELEC document ID'].isdigit(): r['ELEC document ID'] = ''
    committee_people[r['Committee']].add(who)
    key = (r['ELEC document ID'] or (r['Date filed'], r['Committee'], r['Election'], r['Form'], r['Period'], r['Amendment no.'], num(r['Amount received (this report)'])))
    if key in fil: return
    s = summ.get(r['ELEC document ID'], {})
    fil[key] = {'date_filed': r['Date filed'], 'committee_as_filed': r['Committee'], 'election': r['Election'],
        'form': r['Form'], 'period': r['Period'], 'amendment_no': r['Amendment no.'],
        'received_this_report': num(r['Amount received (this report)']), 'spent_this_report': num(r['Amount spent (this report)']),
        'opening_balance': s.get('opening_balance',''), 'closing_balance': s.get('closing_balance',''),
        'elec_document_id': r['ELEC document ID'],
        'text_readable': 'no document posted on ELEC' if not r['ELEC document ID'] else '' if not s else ('yes' if s.get('text_layer')=='yes' else 'no: scanned paper form, items not read'),
        'expenditures_listed': ''}
for r in rd('out/md-filings.csv'):
    subj = r['_subject']
    who = 'Old Bridge Republican municipal committee' if 'Republican municipal' in subj else 'Old Bridge Democratic municipal committee' if 'Democratic municipal' in subj else short(subj)
    if not r.get('Committee'):
        r['Committee'] = 'OLD BRIDGE REPUBLICAN COUNTY CMTE' if 'Republican' in subj else 'OLD BRIDGE DEMOCRATIC COUNTY CMTE'
    add_filing(r, who)
# former officials and losing candidates for mayor and council, 2016-2026 ('candidate' = the person's name)
for r in rd('new-candidates/filings.csv'):
    for who in r['candidate'].split('; '): add_filing(r, who)
SLATES = {'DECARO AHEARN FISCHER & MERWIN 2023 OLD BRIDGE DEMOCRATS': '2023 Democratic slate (DeCaro, Ahearn, Fischer, Merwin)',
    'GUALTIERI-DECARO FISCHER MERWIN & MACGWYER 2023 OLD BRIDGE DEMOCRATS': '2023 Democratic slate (Gualtieri-DeCaro, Fischer, Merwin, MacGwyer)',
    'MERWIN ARBIOL DUNGEE & MAHER OLD BRIDGE DEMOCRATS WIN WITH DAVE': '2019 Democratic slate (Merwin, Arbiol, Dungee, Maher)',
    'RAZZOLI TIER & GIORDANO OLD BRIDGE REPUBLICANS': '2025 Republican slate (Razzoli, Tier, Giordano)',
    'PANOS GREEN MOLLIS & ROSENCRANZ FOR COUNCIL': '2017 Republican slate (Panos, Greene, Mollis & Rosencranz)'}
for k, v in SLATES.items(): committee_people[k] = {v}
# latest version of each report (amendments repeat what they correct)
grp = collections.defaultdict(list)
for k, f in fil.items():
    if f['form'].startswith(('R-','RQ','CQ','C-')): grp[(f['committee_as_filed'], f['election'], f['form'], f['period'])].append(f)
for g in grp.values():
    g.sort(key=lambda f: (int(f['amendment_no'] or 0), f['date_filed']))
    for f in g: f['latest_version'] = 'yes' if f is g[-1] else 'no (amended later)'
for f in fil.values(): f.setdefault('latest_version', '')
for f in fil.values(): f['who'] = '; '.join(sorted(committee_people[f['committee_as_filed']]))
docinfo = {f['elec_document_id']: f for f in fil.values()}

# ---- expenditures ----
SCHED = {'8': 'campaign / operating expense', '9': 'other expenditure', '10': 'contribution to a candidate or committee', '11': 'spent on behalf of a candidate or committee'}
exp = []; nexp = collections.Counter()
for r in rd('out/expenditures.csv'):
    f = docinfo.get(r['elec_doc_id'])
    if not f: continue
    nexp[r['elec_doc_id']] += 1
    exp.append({'date': iso(r['date']), 'amount': float(r['amount']), 'payee_as_filed': noaddr(r['payee']), 'payee_city': r['payee_city'],
        'payee_state': r['payee_state'], 'purpose_as_filed': noaddr(r['purpose']), 'type': SCHED[r['schedule']], 'check_no': r['check_no'],
        'committee_as_filed': f['committee_as_filed'], 'who': f['who'], 'election': f['election'], 'report_form': f['form'],
        'report_filed': f['date_filed'], 'latest_version': f['latest_version'], 'elec_document_id': r['elec_doc_id']})
for f in fil.values():
    if f['elec_document_id'] in nexp: f['expenditures_listed'] = nexp[f['elec_document_id']]

# ---- contributions received ----
don = {r['elec_link']: r for r in rd('../civic-web/donations.csv')}
gifts = []; seen = set(); made = []
UNCONFIRMED = ('Richard Dunn', 'Planning Board')   # same-name matches never confirmed: left out
for r in rd('out/md-gifts.csv'):
    link = r['elec_link']
    key = link or (r['Date'], r['Amount'], r['Donor'], r['Recipient committee'])
    row = {'date': r['Date'], 'amount': num(r['Amount']), 'donor_as_filed': noaddr(r['Donor']), 'donor_type': r['Donor type'], 'kind': r['Kind'],
        'employer_as_filed': noaddr(r['Employer']), 'occupation': noaddr(r['Occupation']), 'donor_city': r['Donor city'],
        'recipient_committee_as_filed': r['Recipient committee'], 'election': r['Election'], 'elec_record': link}
    if r['_direction'] == 'made':
        if any(u in r['_subject'] for u in UNCONFIRMED): continue
        if (key, r['_subject']) in seen: continue
        seen.add((key, r['_subject'])); row['official'] = short(r['_subject']); made.append(row); continue
    if key in seen: continue
    seen.add(key)
    d = don.get(link, {})
    subj = r['_subject']
    row['who'] = '; '.join(sorted(committee_people.get(r['Recipient committee'], set()))) or d.get('recipient') or ('Old Bridge Republican municipal committee' if 'Republican' in r['_section'] else 'Old Bridge Democratic municipal committee' if 'Democratic' in r['_section'] else short(subj))
    row['firm_id'] = d.get('firm_id', ''); row['tied_to_firm_by'] = d.get('firm_basis', '')
    gifts.append(row)

# ---- former officials and losing candidates: gifts received ----
# 'who' from new-candidates/candidates.csv by committee (the filings' names first, so one person has one name)
cand = rd('new-candidates/candidates.csv')
cand_who = {}
for c in cand:
    for cm in re.findall(r'([^;]+?) \(ELEC entity \d+\)', c['ELEC committee names found']):
        cm = cm.strip()
        if not c.get('_who') and cm in committee_people and cm not in SLATES: c['_who'] = '; '.join(sorted(committee_people[cm]))
        if cm not in SLATES: cand_who.setdefault(cm, c['name'])
    if not c.get('_who'): c['_who'] = c['name']
def firmkey(s):
    s = re.sub(r'&', ' AND ', (s or '').upper())
    s = re.sub(r'\b(LLC|L L C|LLP|INC|INCORPORATED|CORP|CORPORATION|CO|PC|P C|PA|LTD|THE)\b', ' ', re.sub(r'[^A-Z0-9& ]', ' ', s))
    return re.sub(r'\s+', '', s)
firm_by_key = {}
for f in rd('../civic-web/firms.csv'):
    for sp in [f['name']] + f['spellings_seen'].split('; '):
        if len(firmkey(sp)) > 3: firm_by_key.setdefault(firmkey(sp), f['firm_id'])
ELECTION = {'P': 'Primary', 'G': 'General', 'S': 'Special'}
for r in rd('new-candidates/contributions.csv'):
    if r['elec_link'] in seen: continue
    seen.add(r['elec_link'])
    yr, t = (r['election'].split() + [''])[:2]
    dtype = r['type'].title(); fid = basis = ''
    if dtype == 'Individual':
        fid = firm_by_key.get(firmkey(r['employer']), '') if r['employer'] else ''
        if fid: basis = f"gift by an individual whose employer is listed as {r['employer']}"
    else:
        fid = firm_by_key.get(firmkey(r['donor']), ''); basis = 'firm gift' if fid else ''
    gifts.append({'date': r['date'], 'amount': num(r['amount']), 'donor_as_filed': noaddr(r['donor']), 'donor_type': dtype, 'kind': r['kind'].title(),
        'employer_as_filed': noaddr(r['employer']), 'occupation': noaddr(r['occupation']), 'donor_city': re.sub(r',\s*([A-Z]{2})$', r' \1', r['city'].strip()),
        'recipient_committee_as_filed': r['recipient'], 'election': f"{yr} {ELECTION.get(t, t)}".strip(), 'elec_record': r['elec_link'],
        'who': '; '.join(sorted(committee_people.get(r['recipient'], set()))) or cand_who.get(r['recipient'], ''),
        'firm_id': fid, 'tied_to_firm_by': basis})

# ---- naming rule ----
OFFICIAL_SURNAMES = {short(s).split()[-1].upper() for s in OFFICIALS}
def is_person(name, dtype=''):
    if dtype and dtype.lower().startswith('individual'): return True
    if dtype: return False
    return bool(re.match(r"^[A-Z'`.-]+(?: [A-Z'`.-]+)?, [A-Z]", name or '')) and not re.search(r'\b(LLC|INC|CORP|PC|LLP|COMMITTEE|CMTE|ASSOC|PAC|LOCAL)\b', name)
def hide(name, dtype=''):
    if NAMES == 'elec' or not is_person(name, dtype): return name
    if (name or '').split(',')[0].strip().upper() in OFFICIAL_SURNAMES: return name
    return '(private individual)'
for g in gifts: g['donor_as_filed'] = hide(g['donor_as_filed'], g['donor_type'])
for e in exp: e['payee_as_filed'] = hide(e['payee_as_filed'])

# ---- committees ----
com = collections.defaultdict(lambda: {'filings': 0, 'first': '9999', 'last': ''})
for f in fil.values():
    c = com[f['committee_as_filed']]; c['filings'] += 1; c['first'] = min(c['first'], f['date_filed']); c['last'] = max(c['last'], f['date_filed'])
gsum = collections.defaultdict(lambda: [0, 0.0])
for g in gifts: gsum[g['recipient_committee_as_filed']][0] += 1; gsum[g['recipient_committee_as_filed']][1] += g['amount'] or 0
esum = collections.defaultdict(float)
for e in exp:
    if e['latest_version'] != 'no (amended later)': esum[e['committee_as_filed']] += e['amount']
crow = []
for name in sorted(set(com) | set(gsum)):
    c = com.get(name, {'filings': 0, 'first': '', 'last': ''})
    crow.append({'committee_as_filed': name, 'who': '; '.join(sorted(committee_people.get(name, []))), 'filings': c['filings'],
        'first_filing': c['first'] if c['first'] != '9999' else '', 'last_filing': c['last'],
        'itemized_contributions': gsum[name][0], 'itemized_contributions_total': round(gsum[name][1], 2),
        'expenditures_listed_total': round(esum[name], 2)})

# ---- firms that gave and got township work ----
firms = {r['firm_id']: r for r in rd('../civic-web/firms.csv')}
app = rd('../civic-web/appointments.csv')
gave = collections.defaultdict(list)
for g in gifts:
    if g['firm_id']: gave[g['firm_id']].append(g)
work = collections.defaultdict(list)
for a in app:
    if a['firm_id'] in gave: work[a['firm_id']].append(a)
firm_gifts = [dict(g, firm=firms.get(g['firm_id'], {}).get('name', g['firm_id'])) for fid in gave for g in gave[fid]]
firm_work = [{'firm_id': a['firm_id'], 'firm': a['firm'], 'year': a['year'], 'date': a['date'], 'body': a['body'], 'role': a['role'],
              'process_as_written': a['award_type'], 'amount_not_to_exceed': a['amount_nte'], 'resolution_no': a['resolution_no'],
              'contract_no': a['contract_no'], 'action': a['action'], 'source_doc': a['source_doc'], 'page': a['page'], 'page_link': a['page_link'],
              'words_in_record': a['evidence']} for fid in work for a in work[fid]]

# ---- pay-to-play (Form BE) filings that name Old Bridge bodies ----
be_k = [r for r in rd('../civic-web/wider/elec/be-old-bridge-contracts.csv')]
be_c = [r for r in rd('../civic-web/wider/elec/be-contributions.csv') if r['old_bridge_recipient']]
for r in be_c: r['contributor_as_filed'] = hide(r['contributor_as_filed'])

# ---- write ----
GK = ['date','amount','donor_as_filed','donor_type','kind','employer_as_filed','occupation','donor_city','recipient_committee_as_filed','who','election','firm_id','tied_to_firm_by','elec_record']
wr('contributions.csv', sorted(gifts, key=lambda g: (g['date'], g['recipient_committee_as_filed'])), GK)
wr('expenditures.csv', sorted(exp, key=lambda e: (e['committee_as_filed'], e['date'])), list(exp[0]))
FK = ['date_filed','committee_as_filed','who','election','form','period','amendment_no','latest_version','received_this_report','spent_this_report','opening_balance','closing_balance','expenditures_listed','text_readable','elec_document_id']
wr('filings.csv', sorted(fil.values(), key=lambda f: (f['committee_as_filed'], f['date_filed'])), FK)
wr('committees.csv', crow, list(crow[0]))
wr('gifts-by-officials.csv', sorted(made, key=lambda g: (g['official'], g['date'])), ['official'] + [k for k in GK if k not in ('who','firm_id','tied_to_firm_by')])
wr('firm-gifts.csv', sorted(firm_gifts, key=lambda g: (g['firm'], g['date'])), ['firm_id','firm'] + [k for k in GK if k not in ('firm_id',)])
wr('firm-township-work.csv', sorted(firm_work, key=lambda a: (a['firm'], a['date'])), list(firm_work[0]))
CK = ['name','who','office','year','election','party','result','results_source_link','elec_committees']
crows = [{'name': c['name'], 'who': c['_who'], 'office': c['office'], 'year': c['year'], 'election': c['primary/general'], 'party': c['party'],
          'result': c['result'].replace('which I could not open', 'which could not be read when this was built').replace('I could not open', 'which could not be read when this was built'),
          'results_source_link': c['results source link'], 'elec_committees': c['ELEC committee names found']} for c in cand]
wr('candidates.csv', crows, CK)
wr('pay-to-play-contracts.csv', be_k, [k for k in be_k[0] if k != 'source_file'] + ['source_file'])
wr('pay-to-play-contributions.csv', be_c, [k for k in be_c[0]])
