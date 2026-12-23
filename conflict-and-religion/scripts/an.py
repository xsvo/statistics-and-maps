import csv,re,json,collections
A='raw/avalon2222/global-conflict-tracker/data/'
h=open('raw/suraj317github/faiths-of-the-world/index.html').read()
P={m[0]:dict(n=m[1],id=int(m[2]),pop=int(m[3]),c=[float(x) for x in m[4].split(',')]) for m in re.findall(r'"?([A-Z_]{3,8})"?:\{"n":"([^"]+)","id":(-?\d+),"r":"[^"]*","p":(\d+),"c":\[([^\]]+)\]\}',h)}
if __name__=='__main__':
  print(len(P)); i=h.find('"AFG":{"n"'); 
  for m in re.finditer('Unaffiliated',h): print(h[m.start()-200:m.start()+100][:300]); break
  g=collections.defaultdict(lambda:collections.Counter())
  for r in csv.DictReader(open(A+'grid_kejadian.csv')):
    if r['negara'] in('Israel','Palestina') and 2016<=int(r['tahun'])<=2025: g[r['lat'],r['lon'],r['negara']][r['jenis'],]+=float(r['korban'])
  for k,v in sorted(g.items()): print(k,dict(v))
  t=collections.Counter()
  for r in csv.DictReader(open(A+'konflik_tahun.csv')):
    if r['negara_utama'] in('Israel','Palestina') and 2016<=int(r['tahun'])<=2025: t[r['konflik'],r['jenis']]+=float(r['korban'])
  print(t)
  for a,b in((7,13),(43,58)):
    print(sorted((p['c'][1],p['n']) for p in P.values() if a<p['c'][1]<b))
  for c in 'IDN MYS KAZ UZB TKM KGZ TJK YEM SYR SDN SOM UKR MMR NGA ETH IND FRA PSE ISR RUS TZA BEN SWE OMN AUT'.split(): print(c,P[c]['c'],P[c]['pop'])
