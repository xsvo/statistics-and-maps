from deaths import *
GI=['Communist','Fascist','Islamic rule','Democracy','Monarchy','Other authoritarian'];GR=['Christian','Muslim','Unaffiliated','Hindu','Buddhist','Other','Jewish']
POP[344].update({y:6.3e6 for y in range(1941,1946)})  # wartime Croatia is not in the population source; keep 1992 on
def run(rec=REC,W0=1900,ov=None):
  D={};L={}
  per={}
  for w,fn in(('i',ov or ideo),('r',relg)):
    PY=collections.Counter();Y=collections.defaultdict(set);SY=collections.Counter()
    for c in POP:
      for y in range(W0,Y1+1):
        if y in POP[c]:
          g=fn(c,y)
          if g:PY[g]+=POP[c][y]+COLP[c].get(y,0);Y[g].add(y);SY[g]+=1
    X=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0,0]));Q=collections.defaultdict(collections.Counter)
    for r in rec:
      ys=[y for y in yrs(r)];n=len(ys)
      for y in ys:
        if y<W0:continue
        g=fn(r['c'],y) or 'Christian'
        for j,k in enumerate(('lo','be','hi')):X[g][r['kind']][j]+=r[k]/n
        Q[g,r['kind']][r['lab'] if r['src'][:4]!='UCDP' else (NAME.get(r['c'],str(r['c']))+': '+r['lab'])]+=r['be']/n
    per[w]=(X,PY,{g:len(v) for g,v in Y.items()},Q,SY)
  return per
if __name__=='__main__':
  p=run();print(dict(NONGOV))
  for w,G in(('i',GI),('r',GR)):
    X,PY,Y,Q,SY=p[w]
    for kinds,lab in((('battle','delib'),'battle+delib'),(('battle','delib','disputed'),'all three')):
      for j,e in enumerate(('low','best','high')):
        T={g:sum(X[g][k][j] for k in kinds) for g in G};a={g:T[g]/Y[g] for g in G if g in Y};b={g:T[g]/PY[g]*1e5 for g in G if g in Y};sa,sb=sum(a.values()),sum(b.values())
        print(w,lab,e,{g:(round(T[g]/1e6,2),'%.1f%%'%(100*a[g]/sa),'%.1f'%b[g],'%.1f%%'%(100*b[g]/sb)) for g in a})
    print(Y,{g:round(v/1e9,1) for g,v in PY.items()},dict(SY))
    print({g:{k:round(v[1]/1e6,2) for k,v in X[g].items()} for g in G})
    for g in G:
      for k in('battle','delib','disputed'):print('  ',g,k,[(a,round(v/1e3)) for a,v in Q[g,k].most_common(7)])
