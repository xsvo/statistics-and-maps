import csv
# Shia % of Muslims, Pew 2009 "Mapping the Global Muslim Population" (low, high); unlisted = under 1% / no estimate
SH=dict(AFG=(10,15),ALB=(0,5),AZE=(65,75),BHR=(65,75),IRN=(90,95),IRQ=(65,70),KWT=(20,25),LBN=(45,55),MYS=(0,2),NGA=(0,5),OMN=(5,10),PAK=(10,15),QAT=(10,10),SAU=(10,15),SYR=(15,20),TJK=(7,7),TUR=(10,15),TKM=(1,1),ARE=(10,10),UZB=(1,1),YEM=(35,40))
rows=[]
for r in csv.DictReader(open('v4_data.csv')):
  if r['muslim_class']!='High': continue
  c=r['code'];lo,hi=SH.get(c,(0,1))
  g='Shia' if lo>50 else 'Neither' if c in('LBN','OMN') else 'Sunni'
  rows.append(dict(c=c,n=r['country'],r=int(r['battle_related_deaths_2016_2025'])/int(r['population_2020_used'])*1e4,lo=lo,hi=hi,listed=c in SH,g=g,k=r['conflict_class'],d=int(r['battle_related_deaths_2016_2025']),pop=int(r['population_2020_used'])))
