import csv
# Pew's Global Christianity (2011): Catholic, Protestant and Orthodox share of each country's population in 2010
RAW=open('pew-2011-christian-denominations.txt').read().strip()
CH=dict((l.split()[0],tuple(map(float,l.split()[1:]))) for l in RAW.split('|'))
from an import P
N=('Catholic','Protestant','Orthodox')
V={r['code']:r for r in csv.DictReader(open('v3_data.csv'))}
OTH=dict(PYF=13.6,WSM=14.1,TON=17.1,ZMB=8.5)  # other Christian, where large
rows=[]
for c,s in CH.items():
  r=V[c];o=sorted(s,reverse=True);tot=sum(s)+OTH.get(c,0)
  rows.append(dict(c=c,n=r['country'],s=s,g=N[s.index(o[0])],near=(o[0]-o[1])/tot<.10,strict=o[0]>50,k=r['conflict_class'],d=int(r['battle_related_deaths_2016_2025']),pop=int(r['population_2020_used']),cs=P[c]['c'][0]))
  rows[-1]['r']=rows[-1]['d']/rows[-1]['pop']*1e4
