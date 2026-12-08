"""Read the pipe tables in private/notebook-campaign-finance/*.md into CSVs.
filings.csv: every '| Date filed |' table row. gifts.csv: every '| Date | Amount | Donor |' row,
tagged with the file's subject, the section heading and whether it was received or made."""
import re, csv, glob, os
SRC='../notebook-campaign-finance'
fil=[]; gifts=[]
def cells(line): return [c.strip() for c in line.strip().strip('|').split('|')]
for path in sorted(glob.glob(SRC+'/*.md')):
    fname=os.path.basename(path)
    if 'overview' in fname: continue
    subject=None; section=''; hdr=None
    for line in open(path, encoding='utf-8'):
        if line.startswith('# '):
            subject=line[2:].strip().replace('Campaign finance records: ','')
        elif line.startswith('## '):
            section=line[3:].strip(); hdr=None
        elif line.startswith('### '):
            hdr=None
        elif line.startswith('|'):
            c=cells(line)
            if c and c[0] in ('Date filed','Date'):
                hdr=c; continue
            if not hdr or set(line.strip())<=set('|-'): continue
            row=dict(zip(hdr,c)); row['_file']=fname; row['_subject']=subject; row['_section']=section
            if hdr[0]=='Date filed': fil.append(row)
            elif 'Donor' in hdr:
                m=re.search(r'\((https?://[^)]+)\)', row.get('ELEC record',''))
                row['elec_link']=m.group(1) if m else ''
                s=section.lower()
                row['_direction']='made' if ('made' in s or 'planning board' in subject.lower() and section and not s.startswith('2.')) else 'received'
                gifts.append(row)
        else:
            if line.strip()=='' : pass
for name,rows in (('filings',fil),('gifts',gifts)):
    keys=[]
    for r in rows:
        for k in r:
            if k not in keys: keys.append(k)
    with open(f'out/md-{name}.csv','w',newline='') as f:
        w=csv.DictWriter(f,keys); w.writeheader(); w.writerows(rows)
    print(name,len(rows))
