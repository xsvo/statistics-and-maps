import csv,statistics as st
from an import A
def stats(D,P):
  pal,isr=62626,788
  dd={c:v['d'] for c,v in D.items()}; dd['PSE']=pal; dd['ISR']=isr
  TD=sum(dd.values());TP=sum(P[c]['pop'] for c in D)
  o=dict(total=TD,pop=TP,world=TD/TP/10*1e5,mean=st.mean(v['rate'] for v in D.values()),median=st.median(v['rate'] for v in D.values()),n=len(D),split=(pal,isr),zero=sum(v['d']==0 for v in D.values()),g=[])
  for x in range(3):
    cs=[c for c in D if D[c]['x']==x]; d=sum(dd[c] for c in cs);p=sum(P[c]['pop'] for c in cs)
    o['g'].append(dict(n=len(cs),deaths=d/TD*100,pop=p/TP*100,rate=d/p/10*1e5,mean=st.mean(D[c]['rate'] for c in cs),median=st.median(D[c]['rate'] for c in cs),top=sorted(((round(dd[c]/TD*100,1),D[c]['n']) for c in cs),reverse=True)[:4]))
  return o
