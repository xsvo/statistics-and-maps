import csv,collections,sys,pickle;sys.path.insert(0,'.')
from an import P
import chr_data,denom_data
K=dict(Christian='chrstgenpct',Muslim='islmgenpct',Buddhist='budgenpct',Hindu='hindgenpct',Jewish='judgenpct',Unaffiliated='nonreligpct')
OK=['shntgenpct','taogenpct','confgenpct','syncgenpct','anmgenpct','othrgenpct','sikhgenpct','bahgenpct','jaingenpct','zorogenpct']
KEYS=['Christian','Muslim','Unaffiliated','Hindu','Buddhist','Other','Jewish']
W={}
for r in csv.DictReader(open('raw/cow/wrp.csv')):
  if int(r['year'])<1985: continue
  f=lambda k: float(r[k] or 0)
  v={g:f(k) for g,k in K.items()};v['Other']=sum(f(k) for k in OK)
  W[int(r['state']),r['name'],int(r['year'])]=(v,r)
pew={c:dict(zip(KEYS,p['c'])) for c,p in P.items()}
if __name__=='__main__':
  R=pickle.load(open('ev.pkl','rb'));print(sorted({r[6] for r in R}))
  names=collections.defaultdict(dict)
  for (s,n,y),(v,_) in W.items(): names[s,n][y]=max(v,key=v.get)
  print({k:v for k,v in names.items() if len(set(v.values()))>1})
  print({k[1]:k[0] for k in names})
  for n in('NIG','ETH','ERI','CDI','BOS','LEB','TAZ','BFO','SIE','CHA','GNB','SUD','MZM','YUG','RUS','KEN','TOG','BEN','LBR','SRI','CAO','CEN','DRC','SAF','MAC','VIE','ROK','ANG','UGA'):
    print(n,{k[2]:{g:round(x*100) for g,x in v[0].items() if x>.12} for k,v in W.items() if k[1]==n})
