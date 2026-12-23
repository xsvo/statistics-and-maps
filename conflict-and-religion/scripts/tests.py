from calc import *
from functools import partial
def sh(p,w,G,kinds,j=1,per='y'):
  X,PY,Y,Q,SY=p[w];a={g:sum(X[g][k][j] for k in kinds)/(Y[g] if per=='y' else PY[g]) for g in G if g in Y};s=sum(a.values());return {g:round(100*v/s,1) for g,v in a.items()}
A=('battle','delib');B=A+('disputed',)
def show(n,p,w='i',G=GI):print(n,'\n  yr',sh(p,w,G,A),'\n  yr+disp',sh(p,w,G,B),'\n  pp',sh(p,w,G,A,1,'p'))
b=run();show('base',b)
show('Saudi+Yemen as monarchy',run(ov=lambda c,y:'Monarchy' if c in(670,678) and ideo(c,y)=='Islamic rule' else ideo(c,y)))
show('Japan 1932-45 fascist',run(ov=lambda c,y:'Fascist' if c==740 and 1932<=y<=1945 else ideo(c,y)))
show('Congo to monarchy',run(ov=lambda c,y:'Monarchy' if c==211 and y<=1908 else ideo(c,y)))
show('USSR unaffiliated throughout (religion)',(lambda R:R)({**b}),'r',GR)
import ideo as I,calc
o=calc.relg;calc.relg=lambda c,y:'Unaffiliated' if c==365 and 1918<=y<=1991 else o(c,y)
show('  -> ussr unaff',run(),'r',GR);calc.relg=o
rs=[r for r in REC];nm=sum(1 for r in rs);print(nm,sum(r['be'] for r in rs if r['a']<=r['b'])/1e6)
for k in A+('disputed',):print(k,round(sum(r['be'] for r in rs if r['kind']==k)/1e6,2))
