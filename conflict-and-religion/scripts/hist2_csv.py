import sys;sys.path.insert(0,'.')
from hgrp import *
from hist import iso
import csv,json
from osv2 import rowsc
def cname(r):
  c={'DR Congo (Zaire)':'DR Congo','Rwanda':'Rwanda: other killings'}.get(r[6],r[6].split(' (')[0])
  if r[6]=='Rwanda' and r[7]==1994 and 'Government of Rwanda' in r[4]:c='Rwandan genocide (1994)'
  return 'CIV '+c
R=list(rows())+[(r,t,iso(r[6]),g,cname(r)) for r,t,g in rowsc()];O='out/'
mis={c for c in P if c not in PO}
K=collections.defaultdict(lambda:collections.defaultdict(collections.Counter));S=collections.Counter()
T=collections.defaultdict(collections.Counter);G=collections.defaultdict(collections.Counter);mex=collections.Counter();A2=collections.defaultdict(collections.Counter);LH=collections.defaultdict(lambda:[0,0,0])
cy=collections.defaultdict(collections.Counter)
for r,t,c,g,n in R:
  k=(g,n,r[1],r[2],r[6]);a=K[k];b=r[9]
  a['y'][r[7]]+=1;a['v'][t]+=b;a['v']['all']+=b;a['v']['L']+=r[8];a['v']['H']+=r[10]
  if t=='independent':a['v']['il']+=r[8];a['v']['ih']+=r[10];a['s'][r[11].strip().replace('\n',' ')[:70]]+=b;G[g][n]+=b
  z='c_' if n.startswith('CIV ') else '';T[g][z+'all']+=b;T[g][z+t]+=b;T[g]['Tall']+=b;T[g]['Tind']+=b*(t=='independent')
  A2[g][n]+=b;LH[n][0]+=r[8];LH[n][1]+=b;LH[n][2]+=r[10]
  if r[7]>=2012:T[g]['a12']+=b;T[g]['Ti12']+=b*(t=='independent')
  if r[6]=='Mexico' and 2007<=r[7]<=2014:mex[t]+=b
print('mexico 07-14',mex)
PY=collections.Counter();P12=collections.Counter();REL={}
for y in range(1989,2026):
  for c in P:
    p=PO[c].get(y) or (P[c]['pop'] if c in mis or c=='PSE' else 0);x=rel(c,y);PY[x[0]]+=p;P12[x[0]]+=p*(y>=2012);REL[c,y]=x
for g in T:T[g]['py']=PY[g];T[g]['py12']=P12[g]
json.dump({'T':T,'G':G,'A':A2,'LH':LH},open(O+'h2.json','w'))
with open(O+'conflicts-and-civilian-killings-1989-2025.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow('largest_religion_at_the_time,conflict_group,aimed_at_civilians,ucdp_conflict_id,ucdp_conflict_name,country_of_deaths,first_year,last_year,independent_best,independent_low,independent_high,mixed_with_army_or_government_source,army_government_or_rebel_source,no_named_source,source_not_classified,all_ucdp_best,all_ucdp_low,all_ucdp_high,main_independent_sources'.split(','))
  for k,a in sorted(K.items(),key=lambda x:(-T[x[0][0]]['independent'],x[0][0],-G[x[0][0]][x[0][1]],x[0][1],-x[1]['v']['all'])):
    v=a['v'];w.writerow([k[0],k[1].replace('CIV ','Killings of civilians: '),'yes' if k[1].startswith('CIV ') else 'no',*k[2:],min(a['y']),max(a['y']),v['independent'],v['il'],v['ih'],v['mixed'],v['party'],v['unnamed'],v['other'],v['all'],v['L'],v['H'],'; '.join(s for s,_ in a['s'].most_common(4))])
import csv as C
q=list(C.DictReader(open(O+'conflicts-and-civilian-killings-1989-2025.csv')))
print(len(q),sum(int(x['independent_best'])for x in q),sum(int(x['all_ucdp_best'])for x in q),all(sum(int(x[k]) for k in('independent_best','mixed_with_army_or_government_source','army_government_or_rebel_source','no_named_source','source_not_classified'))==int(x['all_ucdp_best']) for x in q))
fl=collections.defaultdict(list)
for (c,y),x in REL.items():
  if not fl[c] or fl[c][-1][1]!=x[0]:fl[c].append((y,x[0]))
print({c:v for c,v in fl.items() if len(v)>1})
for g in T:
  t=T[g];print(g,t['independent'],t['c_independent'],t['Tind'],t['Tall'],[round(1e5*a/b,3) for a,b in((t['Tind'],t['py']),(t['Ti12'],t['py12'] or 1),(t['Tall'],t['py']))]);print('  ',[(n[4:],v,A2[g][n]) for n,v in G[g].most_common() if n[:3]=='CIV'][:9])
print(LH['CIV Rwandan genocide (1994)'])
