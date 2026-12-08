"""Read ELEC e-filed report text (pdftotext -layout) for the summary figures and every itemized
expenditure (Schedules 8, 9, 10, 11). Keeps the payee's name, city and state only (no street address)."""
import re, csv, glob, os, collections
MONEY=r'\$\(?([\d,]+\.\d\d)\)?'
DATE=r'(\d\d/\d\d/\d{4})'
def money(s): return float(s.replace(',',''))
def addr_like(s):
    s=s.strip()
    return bool(re.match(r'^(\d|P\.?\s?O\.?\s*BOX|PO BOX|ONE |TWO |0NE )',s,re.I) or re.search(r'\b[A-Z]{2}\s+\d{5}(-\d{4})?$',s) or re.search(r',\s*[A-Z .]+$',s) and len(s)>25)
def cityst(addr):
    a=re.sub(r'\s+',' ',addr).strip().rstrip(',')
    m=re.search(r'(?:^|,)\s*([A-Za-z .\'-]+?)\s+([A-Z]{2})(?:\s+\d{5}(?:-\d{4})?)?\s*$',a)
    return (m.group(1).strip().title(), m.group(2)) if m else ('','')
def clean_name(n):
    n=re.sub(r'\s{2,}',' ',n).strip()
    n=re.split(r'\s(?:RT|ROUTE|POST OFFICE BOX|P\.?\s?O\.? BOX)\s*\d',n)[0]
    return n.strip(' ,')
def clean_purpose(p):
    p=re.sub(r'\s*-?\s*X{3}-?\s*X{2}-?\s*\d{4}','',p)
    p=re.sub(r'\b\d{3}-\d{2}-\d{4}\b','[number removed]',p)
    return re.sub(r'\s{2,}',' ',p).strip(' -')
SKIP=re.compile(r'Electronic Filing|Page \d+ of \d+|FORM R-|^\s*Account:|Check No|Payee Name|Recipient Name|Disbursed|^\s*Date\s+Amount|SCHEDULE \d+|Office:|^\s*Total ')
summ=[]; exp=[]
for p in sorted(glob.glob('txt/*.txt')):
    doc=os.path.basename(p)[:-4]; L=open(p,errors='ignore').read().replace('\f','').split('\n')
    t='\n'.join(L)
    s={'elec_doc_id':doc}
    for key,pat in (('opening_balance',r'OPENING BALANCE[^$\n]*'+MONEY),('receipts',r'^RECEIPTS\s+\(\+\)\s*'+MONEY),
                    ('expenditures',r'^EXPENDITURES\s+\(-\)\s*'+MONEY),('closing_balance',r'CLOSING BALANCE\s*'+MONEY),
                    ('net_worth',r'Total Net Worth\s*'+MONEY)):
        m=re.search(pat,t,re.M); s[key]=money(m.group(1)) if m else ''
    sched=None; i=0; parsed=collections.Counter()
    while i<len(L):
        line=L[i]
        m=re.search(r'SCHEDULE (\d+) - ',line)
        if m: sched=int(m.group(1)); i+=1; continue
        if sched in (8,9,10,11):
            em=None
            if sched==10:
                m10=re.match(r'^\s*'+DATE+r'\s+(.+?)\s{2,}'+MONEY+r'(?:\s+(\S+))?',line)
                if m10: em=True; date,name,amt,chk=m10.group(1),m10.group(2),m10.group(3),m10.group(4) or ''
                if m10 and re.match(DATE+'$',chk): chk=''   # blank check no.: the next column is the election date
            else:
                mt=re.search(DATE+r'\s+'+MONEY+r'\s*$',line)
                if mt:
                    head=line[:mt.start()]
                    head=re.sub(r'(\s+\$[\d,]+\.\d\d)?(\s+'+DATE+r')?\s*$','',head)
                    head=re.sub(r'(\s+\$[\d,]+\.\d\d)?\s*$','',head)
                    if line[:1]!=' ' or re.match(r'^ {0,5}\S',line):
                        parts=head.strip().split(None,1); chk=parts[0]; name=parts[1] if len(parts)>1 else ''
                    else: chk=''; name=head.strip()
                    date,amt=mt.group(1),mt.group(2); em=bool(name) and not name.startswith('$')
            if em and not SKIP.search(line):
                name=re.sub(r'\s{2,}.*','',name.strip())
                namel=[name]; addr=[]; purpose=[]; j=i+1; mode='name'
                while j<len(L) and j<i+30:
                    x=L[j]; xs=x.strip()
                    if re.search(r'SCHEDULE \d+ - ',x): break
                    if sched==10 and re.match(r'^\s*'+DATE+r'\s+\S',x): break
                    if 'Check No' in x and mode!='name': break
                    if 'Check No' in x and mode=='name': break
                    if re.match(r'^\s*Purpose:?',x):
                        mode='purpose'; purpose.append(re.sub(r'^\s*Purpose:?\s*','',x).split('Comments')[0].strip()); j+=1; continue
                    if re.match(r'^\s*Comments',x) or re.search(r'ALLOCATION OF EXPENDITURES',x):
                        if sched in (10,11) and mode!='purpose': pass
                        mode='done' if mode=='purpose' or sched==10 else mode
                        if mode=='done': break
                    if SKIP.search(x) or not xs: 
                        if mode=='purpose' and not xs: mode='done'; break
                        j+=1; continue
                    if mode=='purpose': purpose.append(xs.split('Comments')[0].strip()); j+=1; continue
                    xs=re.split(r'\s{3,}',xs)[0]
                    if xs.startswith('$'): j+=1; continue
                    if mode=='name' and not addr_like(xs) and ',' not in xs and len(namel)<3: namel.append(xs); j+=1; continue
                    mode='addr'; addr.append(xs); j+=1
                city,st=cityst(' '.join(addr))
                exp.append({'elec_doc_id':doc,'schedule':sched,'check_no':chk,'date':date,'amount':money(amt),
                            'payee':clean_name(' '.join(namel)),'payee_city':city,'payee_state':st,
                            'purpose':clean_purpose(' '.join(x for x in purpose if x))})
                parsed[sched]+=money(amt); i=j; continue
        i+=1
    s['parsed_expenditures']=round(sum(parsed.values()),2)
    s['text_layer']='yes' if len(t.strip())>200 else 'no (scanned)'
    summ.append(s)
for name,rows in (('report-summaries',summ),('expenditures',exp)):
    with open(f'out/{name}.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0])); w.writeheader(); w.writerows(rows)
    print(name,len(rows))
