# who caused each death, with estimates of foreign strikes that the event records do not assign to a government
import who
from who import R,B,S,F,N
from extra import X
SO='Syrian Observatory for Human Rights'
# attacker, victim, kind, low, best, high, strong, what, source, link
E=[('RUS','SYR','battle',7937,18832,18832,0,'Air strikes 2016 to Feb 2024',SO+': 21,203 to Feb 2024 minus 2,371 in 2015; low is civilians only','https://www.syriahr.com/en/326841/'),
('USA','SYR','battle',3384,9485,9485,0,'Coalition strikes, May 2016 to Sept 2022',SO+': 14,424 minus 4,885 to 23 May 2016, minus 54 already in UCDP; low is civilians only','https://www.syriahr.com/en/?p=268861'),
('USA','IRQ','battle',1731,1731,2583,0,'Coalition strikes 2016-17, civilians only','Airwars, lowest estimate of likely civilian deaths; 2016 derived from its totals','https://airwars.org/?p=41608'),
('USA','AFG','battle',2957,2957,8455,0,'Air strikes 2016 to Feb 2020','Bureau of Investigative Journalism: 4,126-10,076 minus 2015 and 187 already in UCDP','https://en.wikipedia.org/wiki/Civilian_casualties_from_the_United_States_drone_strikes'),
('USA','SOM','battle',1129,1129,1536,0,'Strikes 2017-21','New America: 1,479-1,886 to 2021 minus 350 before 2017','https://www.newamerica.org/insights/americas-counterterrorism-wars/'),
('USA','','battle',115,115,115,0,'Strikes on boats, Sept-Dec 2025','US government announcements via NPR','https://www.npr.org/2025/12/31/g-s1-104194/us-military-strikes-drug-boats-survivors'),
('SAU','YEM','battle',6206,6206,9200,0,'Coalition air strikes, civilians only','ACLED: over 9,200 civilians from March 2015 to July 2023, minus about 2,994 for 2015 (67% of 4,468)','https://acleddata.com/yemen-conflict-observatory/actor-profiles/saudi-led-coalition'),
('TUR','SYR','battle',2215,2750,2750,0,'Afrin 2018 and northeast 2019, with allied militias',SO+': Afrin 1,586 fighters, 389 civilians, 91 militia; 2019-20 510 fighters, 146 civilians, 28 soldiers; low leaves out civilians','https://www.syriahr.com/en/188093/')]
def X_(c,k):return next(q for q in X if q[0]==c and q[1]==k)
y=X_('YEM','famine');g=X_('PSE','famine')
E+=[('SAU','YEM','famine',y[2]//2,y[3]//2,y[4],0,'War famine 2016-21, half of the total','Half to the coalition blockade and bombing, half to Yemen’s own side: my assumption. Total: '+y[7],y[8]),
('ISR','PSE','famine',g[2],g[3],g[4],0,'Gaza hunger and disease to Aug 2025',g[7],g[8]),
('ISR','PSE','custody',98,98,98,1,'Palestinian detainees, Oct 2023 to late 2025',X_('ISR','custody')[7],X_('ISR','custody')[8]),
('RUS','UKR','custody',170,170,170,1,'Ukrainian prisoners held by Russia',X_('RUS','custody')[7],X_('RUS','custody')[8]),
('SAU','ETH','civ',655,655,655,0,'Ethiopian migrants killed at the border 2022-23','Human Rights Watch: at least 655, estimated by ten interviewees over 11 crossings','https://www.hrw.org/report/2023/08/21/they-fired-us-rain/saudi-arabian-mass-killings-ethiopian-migrants-yemen-saudi')]
MOVED={('PSE','famine'),('ISR','custody'),('RUS','custody')}
K=('battle','civ','famine','custody','executed')
def build(mode):
  for r in R:r['s']=dict.fromkeys(K,0.);r['w']={k:[0.,0.,0.] for k in K}
  L=[]
  if mode==1:
    for c,v in S.items():
      if c in B:B[c]['s']['battle']+=v[0];B[c]['s']['civ']+=v[1]
    for a,z,k,lo,be,hi,*_ in E:
      if z and k=='battle':B[z]['s']['battle']-=be;assert B[z]['s']['battle']>0
    for q in X:
      c,k,lo,be,hi,so=q[:6]
      if (c,k) in MOVED or (c=='SAU' and be==655):continue
      if (c,k)==('YEM','famine'):lo,be,hi=lo//2,be-be//2,hi
      if so:B[c]['s'][k]+=be
      else:
        for j,v in enumerate((lo,be,hi)):B[c]['w'][k][j]+=v
      L.append((c,'',k,lo,be,hi,so,q[6]+(', half of the total' if (c,k)==('YEM','famine') else ''),q[7],q[8]))
    for c,v in S.items():L.append((c,'','conflict',*[round(B[c]['s']['battle']+B[c]['s']['civ'])]*3,1,'Wars, armed groups and killings of civilians at home','UCDP, minus deaths caused by foreign governments',''))
  else:
    for (a,z),v in F.items():
      B[a]['s']['battle']+=v[0];B[a]['s']['civ']+=v[1];L.append((a,z,'conflict',*[round(sum(v))]*3,1,'Fighting, strikes and killings of civilians','UCDP',''))
    for q in E:
      a,z,k,lo,be,hi,so=q[:7];L.append(q)
      if so:B[a]['s'][k]+=be
      else:
        for j,x in enumerate((lo,be,hi)):B[a]['w'][k][j]+=x
  for r in R:
    q=1e4/r['p2'];r['es']={k:v*q for k,v in r['s'].items()};r['ew']={k:[x*q for x in v] for k,v in r['w'].items()}
    b=sum(r['es'].values());r['all']=r['tot'] if 'all' not in r else r['all'];r['nw']=[b+sum(r['ew'][k][j] for k in K) for j in range(3)]
    r['t0']=r['nw'][1];r['n0']=sum(r['s'].values())+sum(v[1] for v in r['w'].values());r['wk']=sum(v[1] for v in r['ew'].values())>r['t0']/2 and r['t0']>0
  return R,sorted(L,key=lambda q:-q[4])
if __name__=='__main__':
  import statistics as st,collections
  tot=[]
  for m in(1,2):
    build(m);tot.append(sum(r['n0'] for r in R));print('MODE',m,round(tot[-1]))
    for key in('i','dem','g','sub'):
      G=collections.defaultdict(list);[G[r[key]].append(r) for r in R if r[key]]
      for g,v in sorted(G.items(),key=lambda q:-st.mean(r['t0'] for r in q[1])):
        t=sum(r['t0'] for r in v) or 1;print(' ',key,g,len(v),[round(st.mean(r['nw'][j] for r in v),3) for j in(1,0,2)],[(r['n'],round(100*r['t0']/t)) for r in sorted(v,key=lambda r:-r['t0'])[:3]],sum(r['t0']>0 for r in v))
    print([(r['n'],round(r['t0'],2),round(r['n0'])) for r in sorted(R,key=lambda r:-r['t0'])[:22]])
  n=sum(sum(v) for v in N.values());u=sum(sum(v) for d in(S,F) for v in d.values());print('UCDP',n+u,'N',n)
  x=sum(q[3] for q in X);print('expected',u+x+115,'got',sum(tot))
