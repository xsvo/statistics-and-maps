import sys,csv,collections,pickle,os,json
sys.path.insert(0,'.')
from ideo import *
# record: kind(battle/delib/disputed), state, year-range -> spread, low,best,high, label, source
REC=[];NONGOV=collections.Counter()
def add(kind,c,a,b,lo,be,hi,lab,src):REC.append(dict(kind=kind,c=c,a=max(a,1900),b=b,lo=lo,be=be,hi=hi,lab=lab,src=src))
def frac(a,b,lo=1900,hi=1988):
  n=b-a+1;k=max(0,min(b,hi)-max(a,lo)+1);return k/n
# 1 interstate wars, COW 4.0 to 1988 (loser side's losses -> opponents)
WW2={(365,1):{255:.90,360:.04,375:.03,310:.02,325:.01},(255,2):{365:.78,2:.11,200:.11},(740,2):{2:.66,710:.22,200:.10,365:.02},(710,1):{740:1},(2,1):{255:.60,325:.03,740:.37},(200,1):{255:.80,325:.10,740:.10},(20,1):{255:1},(900,1):{740:.6,255:.4},(920,1):{255:1},(560,1):{255:.6,325:.4},(220,1):{255:1},(220,2):{200:1},(290,1):{255:1},(345,1):{255:.75,325:.25},(310,2):{365:1},(360,2):{365:1},(360,1):{255:1},(375,2):{365:1},(355,2):{365:.5,200:.5},(355,1):{255:1},(350,1):{325:.75,255:.25},(325,2):{200:.55,365:.35,2:.10},(325,1):{255:1},(211,1):{255:1},(385,1):{255:1},(210,1):{255:.8,740:.2},(140,1):{255:1},(712,1):{740:1},(530,1):{325:1}}
WW1={(365,1):{255:.60,300:.32,640:.08},(255,2):{220:.45,200:.33,365:.17,2:.05},(300,2):{365:.60,325:.33,345:.07},(200,1):{255:.9,640:.1},(220,1):{255:.99,640:.01},(325,1):{300:.95,255:.05},(360,1):{255:.5,300:.4,355:.1},(345,1):{300:.75,355:.25},(640,2):{200:.5,365:.5},(355,2):{220:.4,345:.3,200:.2,350:.1},(2,1):{255:1},(211,1):{255:1},(235,1):{255:1},(350,1):{355:1},(740,1):{255:1}}
W=collections.defaultdict(list)
for r in rd(C+'Inter-StateWarData_v4.0.csv'):
  if r['WarNum'] and int(r['EndYear1'])>=1900 and int(r['StartYear1'])<=1988:W[r['WarNum'],r['WarName']].append(r)
EQ=os.environ.get('EQ')
for (n,nm),R in W.items():
  for r in R:
    d=f(r['BatDeath'])
    if d<=0:continue
    c=int(r['ccode']);s=int(r['Side']);a=int(r['StartYear1']);b=max(int(r['EndYear1']),int(r['EndYear2']))
    M=WW1 if nm=='World War I' else WW2 if nm=='World War II' else None
    if M: sp=M[c,s]
    else:
      op=[q for q in R if int(q['Side'])!=s];w={int(q['ccode']):(1 if EQ else max(f(q['BatDeath']),1)) for q in op};t=sum(w.values());sp={k:v/t for k,v in w.items()}
    for k,p in sp.items():
      k0=k
      b2=b
      if M is WW1 and k==365:b2=1917
      if M is WW2 and k==325:b2=min(b,1943)
      add('battle',k,a if a>=1900 else 1900,b2,d*p,d*p,d*p,nm,'COW Inter-State War 4.0')
# 2 colonial and other extra-state
X=collections.defaultdict(list)
for r in rd(C+'Extra-StateWarData_v4.0.csv'):
  if r['WarNum'] and int(r['EndYear1'])>=1900 and int(r['StartYear1'])<=1988:X[r['WarNum'],r['WarName']].append(r)
for (n,nm),R in X.items():
  d=sum(max(0,f(r['NonStateDeaths'])) for r in R);st_=[(int(r['ccode1']),max(f(r['BatDeath']),1),r) for r in R if int(r['ccode1'])>0]
  if nm.startswith('Soviet Quagmire') or nm.startswith('Khmer Ins'):pass
  t=sum(x[1] for x in st_)
  NONGOV['ext']+=sum(x[1] for x in st_)
  for c,w,r in st_:
    a,b=int(r['StartYear1']),int(r['EndYear1']);k=frac(a,b)
    if d:add('battle',c,a,min(b,1988),d*w/t*k,d*w/t*k,d*w/t*k,nm,'COW Extra-State War 4.0')
# 3 civil wars
for r in rd(C+'Intra-State-Wars-v5.1/INTRA-STATE WARS v5.1 CSV.csv'):
  if not r['WarNum'] or int(r['EndYr1'])<1900 or int(r['StartYr1'])>1988:continue
  a=int(r['StartYr1']);b=max(int(r['EndYr1']),int(r['EndYr2']));c=int(r['CcodeA'])
  B,A,T=f(r['DeathsSideB']),f(r['DeathsSideA']),f(r['TotalBDeaths']);k=frac(a,b)
  if B<0:B=T/2 if T>0 else 0
  if A<0:A=T/2 if T>0 else 0
  NONGOV['civ']+=A*k
  if c>0 and B>0:add('battle',c,1918 if r['WarNum']=='677' else a,min(b,1988),B*k,B*k,B*k,r['WarName'],'COW Intra-State War 5.1')
  elif B>0:NONGOV['civ']+=B*k
# 4 UCDP 1989-2025
Z=collections.defaultdict(lambda:[0,0,0]);
def gl(s):return [int(float(x)) for x in str(s).replace(';',',').split(',') if x.strip()]
for r in csv.DictReader(open('raw/ged/ged261-csv/GEDEvent_v26_1.csv',encoding='utf-8')):
  y=int(r['year']);t=r['type_of_violence'];be,lo,hi=float(r['best']),float(r['low']),float(r['high'])
  ga,gb=gl(r['gwnoa']),gl(r['gwnob']);A=r['side_a'].startswith('Government');Bg=r['side_b'].startswith('Government')
  if t=='2':NONGOV['nonstate89']+=be;continue
  if t=='3':
    if A:
      for c in ga:
        z=Z['delib',c,y,r['side_a']+' - civilians'];z[0]+=lo/len(ga);z[1]+=be/len(ga);z[2]+=hi/len(ga)
    else:NONGOV['osv89']+=be;NONGOV['IS osv']+=be*(r['side_a']=='IS')
    continue
  da,db=float(r['deaths_a']),float(r['deaths_b']);o=max(0,be-da-db)
  for S,G,x in((A,ga,db+o/2),(Bg,gb,da+o/2)):
    if S and G:
      for c in G:
        q=x/be if be else .5;z=Z['battle',c,y,r['conflict_name']];z[0]+=lo*q/len(G);z[1]+=x/len(G);z[2]+=hi*q/len(G)
    else:
      NONGOV['ucdp rebels']+=x;NONGOV['IS']+=x*('IS'==r['side_b'])
for (k,c,y,l),(a,b,h) in Z.items():add(k,c,y,y,a,b,h,l,'UCDP GED 26.1')
# 5 deliberate killing 1900-1988 (thousands)
R_='Rummel 1997, low and mid';K=1000
for c,a,b,lo,be,hi,l,s in [
(255,1933,1945,7400,11000,20946,'Nazi killing: Holocaust, Soviet prisoners, reprisals','Snyder 2011; high Rummel'),
(365,1918,1922,50,140,600,'Red Terror','Leggett and others, via Wikipedia'),
(365,1923,1953,800,1000,6000,'Stalin-era executions','Archives and Wheatcroft; high Snyder, counts famine as killing'),
(740,1937,1945,3056,5964,10595,'Japanese killing of civilians and prisoners','Rummel 1997'),
(710,1927,1931,100,316,1000,'Chinese White Terror','range via Wikipedia, middle is geometric'),
(710,1932,1949,0,0,5912,'Other Nationalist Chinese killing','high Rummel low'),
(640,1915,1918,900,1500,2700,'Armenian, Assyrian and Greek genocides','ranges via Wikipedia'),
(640,1919,1923,0,665,878,'Turkey 1919-23',R_),(640,1937,1938,14,31,70,'Dersim','range via Wikipedia'),
(344,1941,1945,248,369,548,'Ustashe Croatia','range via Wikipedia'),(360,1941,1944,280,300,484,'Romania, Holocaust','Snyder 2011; high Rummel'),
(310,1919,1944,0,101,123,'Hungary (Horthy)',R_),(355,1934,1944,0,50,50,'Bulgaria',R_),(220,1940,1943,0,32,32,'Vichy France',R_),
(325,1922,1943,83,220,229,'Fascist Italy in Libya and Ethiopia',R_),(230,1939,1945,25,50,200,'Franco, after the war','about 50,000, attributed to Casanova but not re-checked; range via Wikipedia'),(230,1936,1938,0,27,102,'Spanish Republic side',R_),
(365,1900,1917,0,530,1066,'Tsarist Russia',R_),(255,1904,1908,34,61,110,'Herero and Nama genocide','range via Wikipedia, middle is geometric'),
(710,1917,1926,0,651,910,'Chinese warlords',R_),(345,1945,1948,50,100,585,'Tito, after the war','Rummel; high Rummel low'),
(200,1940,1945,212,290,1291,'British area bombing of Germany','60% of 353-635 thousand; high Rummel all British'),
(2,1942,1945,471,590,1634,'US bombing of Germany and Japan','40% of German and all Japanese toll; high Rummel all US'),
(220,1946,1962,0,128,167,'French colonial wars',R_),(214,0,0,0,0,0,'','')]:
  if a:add('delib',c,a,b,lo*K,be*K,hi*K,l,s)
# Figures from the Targeted Mass Killing dataset are not republished here; see REPRODUCE.md for how to fill this file in.
TM=[(int(r['cow_code']),int(r['first_year']),int(r['last_year']),float(r['deaths_thousands']),r['label']) for r in csv.DictReader(open('raw/tmk-values.csv'))]
for c,a,b,v,l in TM:
  if a:
    hi={'Bangladesh 1971':3000,'Khmer Rouge':2035,'Burundi 1972':300,'Indonesia 1965-66':1000}.get(l,2*v);add('delib',c,a,b,v*500,v*K,hi*K,l,'Targeted Mass Killing dataset; range is half to double unless noted')
# 6 famine, forced labor, deportation (thousands)
for c,a,b,lo,be,hi,l,s in [
(365,1921,1922,1000,5000,5000,'Soviet famine 1921-22','Wikipedia list of famines'),(365,1932,1933,5500,5700,7000,'Soviet famine 1932-33','Wheatcroft & Davies; Ellman; Andreev'),(365,1946,1947,1000,1250,1500,'Soviet famine 1946-47','Ellman'),(365,1930,1953,1050,1700,6000,'Gulag','Healey; Ellman; high Alexopoulos'),(365,1930,1950,700,800,1000,'Soviet deportations','Pohl'),
(710,1959,1961,15000,28700,55000,'Great Chinese Famine','range via Wikipedia, middle is geometric'),(811,1975,1978,300,500,1000,'Cambodian famine','Wikipedia list of famines'),(530,1983,1985,400,490,600,'Ethiopian famine 1983-85','Wikipedia list of famines'),(731,1995,2000,200,837,3500,'North Korean famine','Wikipedia list of famines'),
(200,1900,1902,500,1000,2000,'Indian famine 1899-1902','rough share of the 1896-1902 toll, an assumption'),(200,1943,1944,2100,2100,3800,'Bengal famine','Wikipedia'),(200,1914,1919,400,763,763,'Blockade of Germany','Wikipedia; low Rummel'),(200,1900,1902,42,48,48,'Boer War camps','about 28,000 Boers plus 14,154 to 20,000 Black Africans (SA History Online); Boer figure not re-checked'),(220,1900,1940,0,200,200,'French colonial forced labor','Rummel, forced labor'),
(211,1900,1908,350,900,3500,'Congo Free State (king’s own colony until 1908)','Sanderson 1-5 million for 1885-1908; share after 1900 is an assumption'),
(235,1900,1974,665,665,1000,'Portuguese colonial forced labor','Rummel, forced labor'),(255,1941,1944,300,300,300,'Greek famine','Wikipedia list of famines'),(740,1944,1945,2000,3500,4400,'Famines in Java and Vietnam','Wikipedia list of famines'),
(710,1938,1938,400,500,893,'Yellow River flood','Bi and Wang, via Wikipedia; high is a disputed 1948 count'),(710,1942,1943,700,1450,3000,'Henan famine','range via Wikipedia'),(70,1900,1911,0,618,855,'Mexican forced labor before 1911','Rummel'),
(475,1967,1970,1000,1400,2000,'Biafra famine','Wikipedia'),(290,1945,1947,417,500,1585,'Expulsion of Germans','Rummel'),(625,1988,1988,100,100,100,'Sudan famine 1988','Wikipedia list of famines'),(625,1998,1998,70,70,70,'Sudan famine 1998','Wikipedia list of famines'),(625,2003,2005,100,200,300,'Darfur, hunger and disease','Wikipedia list of famines'),(625,2024,2025,0,522,522,'Sudan hunger 2024-25','Wikipedia list of famines'),
(530,2020,2022,100,173,200,'Tigray, hunger','Wikipedia list of famines'),(670,2015,2021,40,113,113,'Yemen, hunger and disease (half to the Saudi-led side)','UNDP 2021: 377,000 deaths, 60% indirect; split between sides is an assumption'),(530,1958,1973,100,160,160,'Ethiopian famines under the emperor','Wikipedia list of famines')]:add('disputed',c,a,b,lo*K,be*K,hi*K,l,s)
def yrs(r):
  return range(r['a'],r['b']+1)
if __name__=='__main__':
  pass
