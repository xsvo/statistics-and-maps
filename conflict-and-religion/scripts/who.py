# splits every UCDP death 2016-2025 into: own side (S), inflicted by a foreign government (F, by attacker), or neither (N)
import csv,collections,sys
sys.path.insert(0,'.')
from extra import full,X
R=full();B={r['c']:r for r in R}
AL={'DR Congo (Zaire)':'COD','Yemen (North Yemen)':'YEM','Russia (Soviet Union)':'RUS','Myanmar (Burma)':'MMR','Cambodia (Kampuchea)':'KHM','Zimbabwe (Rhodesia)':'ZWE','United States of America':'USA','Bosnia-Herzegovina':'BIH','Ivory Coast':'CIV','Madagascar (Malagasy)':'MDG','Kingdom of eSwatini (Swaziland)':'SWZ','eSwatini (Swaziland)':'SWZ','Serbia (Yugoslavia)':'SRB','Macedonia, FYR':'MKD','North Macedonia':'MKD','DR Congo':'COD'}
AL.update({r['n']:r['c'] for r in R})
def code(n):return AL.get(n)
EXC={'IS','JAS','Al-Shabaab','Taleban'}   # groups whose attacks across a border are their own, not the other government's
PAL={'Hamas','PIJ','PRC','PFLP','Fatah','PNA','Palestinian Mujahideen Movement','DFLP'}
S=collections.defaultdict(lambda:[0,0]);F=collections.defaultdict(lambda:[0,0]);N=collections.defaultdict(lambda:[0,0]);skip=collections.Counter()
def load():
  for e in csv.DictReader(open('raw/ged/ged261-csv/GEDEvent_v26_1.csv',encoding='utf-8')):
    if int(e['year'])<2016:continue
    t=e['type_of_violence'];z=code(e['country']);best=int(e['best']);da,db,dc,du=(int(e[k]) for k in('deaths_a','deaths_b','deaths_civilians','deaths_unknown'))
    if e['country']=='Israel':
      a=e['adm_1'];la,lo=float(e['latitude']),float(e['longitude'])
      if a in('Gaza Strip','West Bank') or (not a and 34.2<lo<34.56 and 31.2<la<31.6):z='PSE'
    if z not in B:skip[e['country']]+=best;continue
    A,Bn=e['side_a'],e['side_b'];k=1 if t=='3' else 0
    ga=[code(q.replace('Government of ','').strip()) for q in A.split(', Government of ')] if A.startswith('Government of ') else []
    gb=[code(Bn.replace('Government of ',''))] if Bn.startswith('Government of ') else []
    if ga==['GBR','USA']:ga=['USA']
    assert None not in ga+gb,(A,Bn)
    if t=='2' or (t=='3' and not ga and A!='Hamas'):S[z][k]+=best;continue
    if t=='3':
      if A=='Hamas':ga=['PSE']
      for g in ga:(S[z] if g==z else F[g,z])[k]+=best/len(ga)
      continue
    if gb:   # government against government
      ot=dc+du
      if z in ga:F[gb[0],z][0]+=da+ot;N[z][0]+=db
      elif z in gb:F[ga[0],z][0]+=db+ot;N[z][0]+=da
      elif set(ga+gb)=={'IRN','ISR'}:F['ISR',z][0]+=da+ot;F['IRN',z][0]+=db
      else:F[ga[0],z][0]+=db+ot;F[gb[0],z][0]+=da
      continue
    if Bn in PAL and ga==['ISR']:
      if z=='ISR':F['PSE',z][0]+=da+dc+du;N[z][0]+=db
      else:F['ISR',z][0]+=best-da;N[z][0]+=da
      continue
    if Bn=='Hezbollah' and ga==['ISR'] and z=='ISR':N[z][0]+=best;continue
    if not ga or z in ga or (Bn in EXC and ga[0]!='TUR'):S[z][0]+=best;continue
    if Bn=='Forces of the Presidential Leadership Council' and z=='SAU':F['YEM',z][0]+=best-da;N[z][0]+=da;continue
    F[ga[0],z][0]+=best-da;N[z][0]+=da
load()
for r in R:
  c=r['c'];a=[S[c][i]+N[c][i]+sum(v[i] for (g,z),v in F.items() if z==c) for i in(0,1)]
  if abs(a[0]-r['dl'])>.5 or abs(a[1]-r['civ'])>.5:print('MISMATCH',c,a,r['dl'],r['civ'])
if __name__=='__main__':
  print('skip',skip);T=lambda d:[round(sum(v[i] for v in d.values())) for i in(0,1)];print('S',T(S),'F',T(F),'N',T(N))
  for (g,z),v in sorted(F.items(),key=lambda q:-sum(q[1])):
    if sum(v)>=5:print(g,'->',z,[round(x) for x in v])
  print('N',{k:round(sum(v)) for k,v in N.items() if sum(v)>5})
