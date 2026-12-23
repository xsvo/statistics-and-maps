from mix import cls
D={'Constitutional monarchy':'AUS BEL BHS BLZ BRB BTN CAN DNK ESP GBR GRD JAM JPN LCA LSO LUX NLD NOR NZL SLB SWE TON VCT ABW CUW',
'Semi-presidential':'CPV TLS FRA GEO LTU MNG PRT ROU STP LKA TWN GLP GUF MTQ NCL PYF REU',
'Presidential':'ARG BOL BRA CHL COL CRI CYP DOM ECU GHA GTM KEN KOR LBR MEX MWI NAM PAN PER PRY SYC URY USA GUM PRI VIR',
'Parliamentary republic':'ARM AUT BGR CZE DEU EST FIN GRC HRV IRL ISL ISR ITA LVA MDA MKD MLT MNE MUS NPL POL SVK SVN TTO VUT WSM BWA KIR GUY ZAF SUR FSM CHE'}
M={c:k for k,v in D.items() for c in v.split()}
def cls2():
  R=cls()
  for r in R:r['dem']=M[r['c']] if r['i']=='Democracy' else ''
  s={r['c'] for r in R if r['i']=='Democracy'};assert s==set(M) and len(M)==sum(len(v.split()) for v in D.values()),s^set(M)
  return R
if __name__=='__main__':
  import statistics as st
  R=cls2()
  for k in D:
    v=sorted([r for r in R if r['dem']==k],key=lambda r:-r['tot']);t=sum(r['tot'] for r in v)
    print(k,len(v),round(t/len(v),3),[(r['n'],round(100*r['tot']/t)) for r in v[:3]],'after1',round((t-v[0]['tot'])/(len(v)-1),3),'none',sum(r['q1']=='None' for r in v),[round(st.mean(r[q] for r in v if r[q] is not None),2) for q in('pts','tort','disp')])
