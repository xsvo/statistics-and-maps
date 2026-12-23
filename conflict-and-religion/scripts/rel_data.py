import sys,csv;sys.path.insert(0,'.')
from an import P,A
import chr_data,denom_data
KEYS=['Christian','Muslim','Unaffiliated','Hindu','Buddhist','Other','Jewish']
PAL,ISR=62626,788
sub={r['c']:r['g'] for r in chr_data.rows}
sub.update({r['c']:{'Neither':'Other Muslim'}.get(r['g'],r['g']) for r in denom_data.rows})
rows=[]
for r in csv.DictReader(open('v4_data.csv')):
  c=r['code'];p=P.get(c) or P['OWID_KOS'];s=p['c'];o=sorted(s,reverse=True)
  rows.append(dict(c=c,n=r['country'],sh=s,g=KEYS[s.index(o[0])],top=o[0],second=KEYS[s.index(o[1])],gap=o[0]-o[1],k=r['conflict_class'],d=int(r['battle_related_deaths_2016_2025']),pop=p['pop'],r=float(r['deaths_per_100k_per_year']),rx=int(r['battle_related_deaths_2016_2025'])/int(r['population_2020_used'])*1e4,sub=sub.get(c)))
for r in rows: r['dl']=PAL if r['c']=='PSE' else ISR if r['c']=='ISR' else r['d']
