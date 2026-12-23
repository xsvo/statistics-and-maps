import sys,pickle,statistics as st,collections;sys.path.insert(0,'.')
from rel_data import rows
O,lo,hi,pts,vd,D,I=pickle.load(open('rep.pkl','rb'))
pt=collections.defaultdict(list)
for (c,n),v in pts.items():pt[c]+=v
kl=lambda q:'None' if q==0 else 'Low' if q<.1 else 'Moderate' if q<=1 else 'High'
for r in rows:
  c=r['c'];P=r['rx']*0+ (r['pop'])
  r['p2']=r['d']/r['rx']*1e4 if r['rx'] and r['d'] else r['pop']
  r['civ']=O.get(c,0);r['cx']=r['civ']/r['p2']*1e4;r['tot']=r['rx']+r['cx'];r['q0']=kl(r['rx']);r['q1']=kl(r['tot'])
  y=collections.defaultdict(list);[y[a].append(b) for a,b,_ in pt.get(c,[])]
  r['pts']=st.mean(st.mean(v) for v in y.values()) if y else None;r['ptsn']=len(y)
  r['tort']=st.mean(a[1] for a in vd[c]) if c in vd else None;r['vk']=st.mean(a[2] for a in vd[c]) if c in vd else None
  dd=[(D.get(c,{}).get(y,0)+I.get(c,{}).get(y,0)) for y in range(2016,2026)];r['disp']=st.mean(dd)/r['p2']*100;r['has']=c in D or c in I
if __name__=='__main__':
  bad=[(r['n'],r['p2'],r['pop']) for r in rows if abs(r['p2']/r['pop']-1)>.02];print('popdiff',bad)
  G=collections.defaultdict(list);[G[r['g']].append(r) for r in rows]
  m=lambda v,k:st.mean(r[k] for r in v if r[k] is not None)
  md=lambda v,k:st.median(r[k] for r in v if r[k] is not None)
  for g,v in sorted(G.items(),key=lambda x:-m(x[1],'tot')):
    print(g,len(v),'battle %.3f civ %.3f tot %.3f med %.4f->%.4f'%(m(v,'rx'),m(v,'cx'),m(v,'tot'),md(v,'rx'),md(v,'tot')),'high %.1f->%.1f'%tuple(100*sum(r[q]=='High' for r in v)/len(v) for q in('q0','q1')),'pts %.2f n%d tort %.2f n%d'%(m(v,'pts'),sum(r['pts'] is not None for r in v),m(v,'tort'),sum(r['tort'] is not None for r in v)) if any(r['tort'] is not None for r in v) else '', 'disp mean %.2f med %.3f'%(m(v,'disp'),md(v,'disp')),'share5+ %.0f%%'%(100*sum(r['disp']>=1 for r in v)/len(v)))
    for k in('cx','disp','pts'):print('    ',k,[(r['n'],round(r[k],2)) for r in sorted([r for r in v if r[k] is not None],key=lambda r:-r[k])[:6]])
  print('class changes',[(r['n'],r['g'],r['q0'],r['q1'],round(r['rx'],3),round(r['tot'],3)) for r in rows if r['q0']!=r['q1']]);print(collections.Counter(r['q0'] for r in rows),collections.Counter(r['q1'] for r in rows))
  print('no pts',[r['n'] for r in rows if r['pts'] is None])
