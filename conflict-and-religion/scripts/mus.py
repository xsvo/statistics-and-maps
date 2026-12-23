from calc import *
def ideo_m(c,y):return 'Islamic rule' if relg(c,y)=='Muslim' else ideo(c,y)
if __name__=='__main__':
  p=run(ov=ideo_m);X,PY,Y,Q,SY=p['i']
  for ks in(('battle','delib'),('battle','delib','disputed')):
   for j in range(3):
    T={g:sum(X[g][k][j] for k in ks) for g in GI};a={g:T[g]/Y[g] for g in GI};b={g:T[g]/PY[g]*1e5 for g in GI}
    print(len(ks),j,{g:(round(T[g]/1e6,2),round(100*a[g]/sum(a.values()),1),round(b[g],1),round(100*b[g]/sum(b.values()),1)) for g in GI})
  print(Y,round(PY['Islamic rule']/1e9,1))
  S=collections.defaultdict(list)
  for c in POP:
    for y in POP[c]:
      if 1900<=y<=2025 and relg(c,y)=='Muslim':S[c].append(y)
  print(len(S),[(NAME.get(c,c),min(v),max(v),len(v)) for c,v in sorted(S.items())])
  for g in GI:
    for k in('battle','delib','disputed'):print(g,k,[(a,round(v/1e3)) for a,v in Q[g,k].most_common(7 if g!='Islamic rule' else 14)])
