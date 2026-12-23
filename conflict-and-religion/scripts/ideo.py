import csv,io,collections,sys
sys.path.insert(0,'.')
C='raw/cow2/'
def rd(f): return list(csv.DictReader(io.StringIO(open(f,encoding='latin-1',newline='').read().replace('\r\n','\n').replace('\r','\n'))))
f=lambda x:float(str(x).replace(',','')) if str(x).strip() not in('','NA','nan') else -9
Y0,Y1=1900,2025
# population by COW state-year (thousands -> people)
POP=collections.defaultdict(dict);NAME={}
for r in rd(C+'nmc/NMC-70-abridged.csv'):
  y=int(r['year']);c=int(r['ccode']);NAME[c]=r['stateabb']
  if y>=Y0 and f(r['tpop'])>0: POP[c][y]=f(r['tpop'])*1000
last=max(y for v in POP.values() for y in v)
for c in POP:
  if last in POP[c]:
    for y in range(last+1,Y1+1):POP[c][y]=POP[c][last]
VD=collections.defaultdict(dict);DEP=collections.defaultdict(dict)
for r in csv.DictReader(open('vdem_ideo.csv')):
  y=int(float(r['year']))
  if y<Y0: continue
  c=int(float(r['COWcode'])) if r['COWcode'] else None
  VD[c][y]=(f(r['v2x_regime']),f(r['v2x_ex_hereditary']))
  p=f(r['e_pop'])
  if p>0: DEP[r['country_text_id'],c][y]=p
def span(t):
  a,b=t;return range(a,b+1)
COM={365:(1918,1991),712:(1924,1990),265:(1949,1990),290:(1947,1989),315:(1948,1989),310:(1948,1989),360:(1947,1989),355:(1946,1989),345:(1945,1991),339:(1945,1991),710:(1950,2025),731:(1948,2025),816:(1945,2025),812:(1976,2025),811:(1975,1991),40:(1960,2025),530:(1975,1990),540:(1975,1991),541:(1975,1990),434:(1975,1989),484:(1970,1991),680:(1967,1990),700:(1978,1991)}
FAS={255:(1933,1945),325:(1922,1943),344:(1941,1945)}
ISL={630:[(1979,2025)],700:[(1992,2001),(2022,2025)],625:[(1989,2018)],670:[(1926,2025)],678:[(1918,1962)]}
DEMX={2:(1900,1919),200:(1900,1918),325:(1900,1921),210:(1900,1945),211:(1914,1945),225:(1900,1970),20:(1900,1920),900:(1900,1905),920:(1900,1900),220:(1944,1946),385:(1900,1945),380:(1900,1920),390:(1900,1945),750:(1947,1951),666:(1948,1948),740:(1946,1951),205:(1922,1922)}
NAT={740:(1932,1945),640:(1909,1945)}
MON={365:[(1900,1917)],300:[(1900,1918)],640:[(1900,1908)],630:[(1900,1978)],710:[(1900,1911)],255:[(1900,1918)],730:[(1900,1910)],600:[(1900,2025)],530:[(1900,1974)],800:[(1900,1932)],740:[(1900,1931)],663:[(1946,2025)],651:[(1922,1952)],645:[(1932,1958)],620:[(1951,1969)],700:[(1900,1973)],790:[(1900,1990),(2002,2006)],760:[(1900,2007)],690:[(1961,2025)],692:[(1971,2025)],694:[(1971,2025)],696:[(1971,2025)],698:[(1900,2025)],835:[(1984,2025)],572:[(1968,2025)],230:[(1900,1930)],235:[(1900,1910)],345:[(1900,1941)],360:[(1900,1940)],355:[(1908,1944)],350:[(1900,1923),(1935,1941)],341:[(1900,1918)],339:[(1928,1939)],811:[(1953,1970)],812:[(1953,1975)],516:[(1962,1966)]}
def ideo(c,y):
  if c in FAS and y in span(FAS[c]):return 'Fascist'
  if c in COM and y in span(COM[c]):return 'Communist'
  if c in ISL and any(y in span(t) for t in ISL[c]):return 'Islamic rule'
  if c in DEMX and y in span(DEMX[c]):return 'Democracy'
  if c in NAT and y in span(NAT[c]):return 'Other authoritarian'
  y0=y;v=VD.get(c,{});
  if y not in v and v: y=min(v,key=lambda a:abs(a-y))
  if not v:return 'Monarchy' if c in MON and any(y0 in span(t) for t in MON[c]) else 'Other authoritarian'
  r,h=v[y]
  if r>=2:return 'Democracy'
  if c in MON and any(y0 in span(t) for t in MON[c]):return 'Monarchy'
  return 'Other authoritarian'
# colonies: dependent units -> ruler
RUL={200:'IND GHA KEN NGA SDN UGA ZMB ZWE BWA LSO MWI MDV SLE SWZ TTO JAM SML BHR BRB CYP FJI GUY HKG KWT MYS MLT MUS SYC SGP SLB QAT IRQ LKA MMR JOR YMD ZZB PSB EGY PNG TZA GMB PAK BGD VCT ARE ZAF'.split(),220:'MLI SEN KHM NER GIN CIV MRT CAF TUN DZA TCD COG DJI GAB LAO MDG BEN VDR VNM SYR LBN MAR CMR TGO COM VUT BFA'.split(),210:['SUR','IDN'],2:['PHL','CUB','HTI','DOM','PRI'],740:['TWN','KOR'],211:['COD','BDI','RWA'],235:['MOZ','CPV','TLS','AGO','GNB','STP'],325:['LBY','SOM','ERI'],365:['UZB','KAZ'],230:['GNQ'],390:['ISL'],560:['NAM'],710:['BTN']}
RUL={i:c for c,v in RUL.items() for i in v}
COLP=collections.defaultdict(lambda:collections.defaultdict(float));un=collections.Counter()
for (i,c),v in DEP.items():
  for y,p in v.items():
    if y in POP.get(c,{}):continue
    if i in RUL:
      R=RUL[i]
      if i in('TZA','CMR','TGO','NAM','RWA','BDI') and y<1916:R=255
      if y in POP.get(R,{}):COLP[R][y]+=p*1000
    else:un[i]+=1
from relt import W
WR=collections.defaultdict(dict)
for (s,n,y),(v,_) in W.items(): WR[int(s)][int(y)]=v
from hist import WR as WI,rel as r_iso
RX={365:('Christian',1900,1944),300:('Christian',1900,1918),730:('Other',1900,1910),344:('Christian',1941,1945),260:None}
from hist import C2I
c2i={}
for r in rd('raw/cow/wrp.csv'):
  if r['name'] in C2I:c2i[int(r['state'])]=C2I[r['name']]
def relg(c,y):
  if c==365 and y<1945 or c in(300,344):return 'Christian'
  if c==730:return 'Other'
  if y>=2010 and c in c2i:return r_iso(c2i[c],y)[0]
  w=WR.get(c) or WR.get({678:679,260:255,816:816,817:816}.get(c,c))
  if not w:return 'Christian' if c<400 else None
  v=w[min(w,key=lambda a:abs(a-y))];return max(v,key=v.get)
if __name__=='__main__':
  print('NMC last',last,'unassigned',un)
  for y in(1900,1913,1938,1950,1975,2000,2025):
    q=collections.Counter()
    for c in POP:
      if y in POP[c]:q[ideo(c,y)]+=(POP[c][y]+COLP[c].get(y,0))/1e6
    print(y,{k:round(v) for k,v in q.items()},round(sum(q.values())))
  for y in(1905,1938,1965,2000):
    o=collections.defaultdict(list)
    for c in POP:
      if y in POP[c]:o[ideo(c,y)].append(NAME[c])
    print(y,{k:' '.join(v) for k,v in o.items()})
  print('rel',[(NAME.get(c,c),y,relg(c,y)) for c,y in((365,1950),(365,1980),(710,1950),(710,1980),(710,2020),(740,1940),(255,1940),(816,1970),(731,1955),(811,1976),(640,1915),(732,1951),(530,1977),(345,1946),(775,1980),(850,1965),(265,1980),(475,1968))],[NAME[c] for c in POP if relg(c,min(POP[c])) is None])
