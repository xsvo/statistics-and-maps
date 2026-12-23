import sys,collections;sys.path.insert(0,'.')
from eq2 import rows
import ideo as I
import csv
inv={}
for c,i in I.c2i.items():inv.setdefault(i,c)
for c,n in I.NAME.items():
  pass
V=collections.defaultdict(dict);cn={}
for r in csv.DictReader(open('vdem_ideo.csv')):
  y=int(float(r['year']))
  if y>=2014:V[r['country_text_id']][y]=(r['v2x_regime'],r['COWcode'])
if __name__=='__main__':
  print(max(y for v in V.values() for y in v),list(rows[0].keys()))
  miss=[]
  G=collections.defaultdict(list)
  for r in rows:
    if r['g']=='Muslim':continue
    v=V.get(r['c'])
    if not v:miss.append((r['n'],r['c'],round(r['p2']),round(r['tot'],2)));continue
    cow=int(float(list(v.values())[0][1])) if list(v.values())[0][1] else None
    ts=[I.ideo(cow,y) if cow else '?' for y in range(2016,2026)]
    k=collections.Counter(ts).most_common();G[k[0][0]].append((r['n'],''.join(t[0] for t in ts) if len(k)>1 else '',round(r['tot'],2)))
  print('MISS',miss)
  for g,v in G.items():print(g,len(v),sorted(v,key=lambda q:-q[2]))
TERR={'ABW':'Democracy','CUW':'Democracy','GLP':'Democracy','GUF':'Democracy','GUM':'Democracy','MTQ':'Democracy','NCL':'Democracy','PRI':'Democracy','PYF':'Democracy','REU':'Democracy','VIR':'Democracy','MAC':'Communist','HKG':'Communist'}
FH={'BHS','BLZ','FSM','GRD','KIR','LCA','TON','VCT','WSM'}
def cls():
  for r in rows:
    c=r['c'];r['by']=''
    if r['g']=='Muslim':r['i']='Muslim-majority';r['how']='largest religion is Islam (Pew 2020)';continue
    if c in TERR:r['i']=TERR[c];r['how']='territory: type of the country that governs it';continue
    if c in FH:r['i']='Democracy';r['how']='not rated by V-Dem; Freedom House electoral democracy';continue
    v=V[c];cow=int(float(list(v.values())[0][1]));ts=[I.ideo(cow,y) for y in range(2016,2026)];k=collections.Counter(ts).most_common()
    k.sort(key=lambda q:(-q[1],-max(i for i,t in enumerate(ts) if t==q[0])))
    r['i']=k[0][0];r['how']='hand list' if r['i']=='Communist' else 'V-Dem, type held in most years';r['by']='' if len(k)==1 else '; '.join(f'{a} {b} years' for a,b in k)
  return rows
if __name__=='__main__':
  print('-----');cls();import statistics as st
  G=collections.defaultdict(list);[G[r['i']].append(r) for r in rows]
  for g,v in sorted(G.items(),key=lambda q:-st.mean(r['tot'] for r in q[1])):
    T=sorted(v,key=lambda r:-r['tot']);mm=lambda k:round(st.mean([r[k] for r in v if r[k] is not None]),2)
    print(g,len(v),[mm(k) for k in('rx','cx','tot','pts','tort','disp')],'med',round(st.median(r['tot'] for r in v),4),'drop1,2',[round(sum(r['tot'] for r in T[k:])/max(1,len(T)-k),2) for k in(1,2)],collections.Counter(r['q1'] for r in v),[(r['n'],round(r['tot']/max(1e-9,sum(x['tot'] for x in v))*100)) for r in T[:3]],'nopts',[r['n'] for r in v if r['pts'] is None][:20])
  o=[r['tot'] for r in rows if r['i']=='Other authoritarian' and r['c']!='UKR'];d=[r['tot'] for r in rows if r['i']=='Democracy' or r['c']=='UKR'];print('UKR dem',st.mean(o),st.mean(d))
  sw=[r['n'] for r in rows if r['by']];print(len(sw),sw)
