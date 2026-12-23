import sys,csv,json,collections,pickle,statistics as st;sys.path.insert(0,'.')
from rel_data import rows
from hist import iso
R={r['c']:r for r in rows};KO=[r['c'] for r in rows if 'Kosovo' in r['n']][0]
# killings of civilians 2016-25; one event-country rule
raw=[r for r in pickle.load(open('ev.pkl','rb')) if r[0]=='3']
O=collections.Counter();lo=collections.Counter();hi=collections.Counter()
for r in raw:
  if r[7]>=2016:c=iso(r[6]);c=KO if c=='OWID_KOS' else c;O[c]+=r[9];lo[c]+=r[8];hi[c]+=r[10]
print('osv total',sum(O.values()),[c for c in O if c not in R])
# PTS
L={'ZAR':'COD','ROM':'ROU','TMP':'TLS','WBG':'PSE'};pts=collections.defaultdict(list);miss=set()
import re
for r in csv.DictReader(open('raw/pts/PTS-2026.csv',encoding='latin-1')):
  y=int(r['Year'])
  if not 2016<=y<=2025: continue
  c=r['WordBank_Code_A'];n=r['Country']
  if 'Kosovo' in n:c=KO
  v=[int(r[k]) for k in('PTS_A','PTS_H','PTS_S') if r[k] not in('NA','')]
  if c in L:c=L[c]
  if c not in R or ('srael' in n and n!='Israel') : miss.add((n,c));
  if v: pts[c if c in R else n,n].append((y,sum(v)/len(v),len(v)))
print('pts years',max(y for v in pts.values() for y,_,_ in v),sorted(map(str,miss)))
print([k for k in pts if k[0] in('ISR','PSE')],'count',len({k[0] for k in pts if k[0] in R}),'missing',[r['n'] for r in rows if r['c'] not in {k[0] for k in pts}])
# vdem
vd=collections.defaultdict(list);vm=set();VM={'XKX':KO}
for r in csv.DictReader(open('vdem_small.csv')):
  if float(r['year'])<2016:continue
  c=VM.get(r['country_text_id'],r['country_text_id'])
  if c in('PSG','PSE'):print('pse' , r['country_name'],r['year'],r['v2cltort_osp']) if float(r['year'])==2024 else 0;c='PSE' if c=='PSE' else 'PSG'
  if c not in R:vm.add((c,r['country_name']))
  if r['v2cltort_osp']:vd[c].append((float(r['year']),float(r['v2cltort_osp']),float(r['v2clkill_osp']),float(r['v2x_clphy'])))
print('vdem miss',vm,len([c for c in vd if c in R]),'no vdem',[r['n'] for r in rows if r['c'] not in vd])
# unhcr
D=collections.defaultdict(lambda:collections.defaultdict(float));um=set();n0=lambda x:0 if x in('-',None) else float(x)
for r in json.load(open('raw/unhcr/pop.json'))['items']:
  c={'XKX':KO}.get(r['coo_iso'],r['coo_iso']);D[c][r['year']]+=n0(r['refugees'])+n0(r['asylum_seekers'])+n0(r['oip'])
  if c not in R:um.add((c,r['coo_name'],n0(r['refugees'])) if r['year']==2024 else 0)
I=collections.defaultdict(dict)
for r in json.load(open('raw/unhcr/idmc.json'))['items']:I[{'XKX':KO}.get(r['coo_iso'],r['coo_iso'])][r['year']]=n0(r['total'])
print('years',sorted({y for v in D.values() for y in v}),sorted({y for v in I.values() for y in v}),um,[c for c in I if c not in R])
print('unrwa',[ (x['year'],x['total']) for x in json.load(open('raw/unhcr/unrwa.json'))['items']][-3:])
for c in('PSE','ISR','SYR','UKR','ETH','SDN'):print(c,dict(D[c]),I.get(c))
pickle.dump((dict(O),dict(lo),dict(hi),{k:v for k,v in pts.items()},dict(vd),{c:dict(v) for c,v in D.items()},dict(I)),open('rep.pkl','wb'))
