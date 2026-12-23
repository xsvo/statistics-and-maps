import sys;sys.path.insert(0,'.')
import pickle,collections
from hgrp import st,rel
from hist import iso
def rowsc():
  for r in pickle.load(open('ev.pkl','rb')):
    if r[0]=='3':yield r,st(r[11]),rel(iso(r[6]),r[7])[0]
if __name__=='__main__':
  T=collections.defaultdict(collections.Counter);A=collections.defaultdict(collections.Counter);E=collections.Counter();rw=collections.Counter();S=collections.Counter()
  for r,t,g in rowsc():
    T[g][t]+=r[9];A[g][r[4],r[6],t=='independent']+=r[9]
    if r[6]=='Rwanda' and r[7]==1994 and 'Government of Rwanda' in r[4]:
      rw[t]+=r[9];rw['L']+=r[8];rw['H']+=r[10];rw['B']+=r[9];E[t,r[11][:90]]+=r[9]
      rw['Li']+=r[8]*(t=='independent');rw['Hi']+=r[10]*(t=='independent')
  print(rw);print(E.most_common(45))
  for g in T:print(g,dict(T[g]),[(k[0].replace('Government of','Gov'),k[1],v) for k,v in A[g].most_common(400) if k[2]][:22])
