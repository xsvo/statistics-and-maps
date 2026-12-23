from core import *
G=[(r['cow_code'] and int(r['cow_code']),int(r['from']),int(r['to']),r['ideology'],r['country']) for r in csv.DictReader(open(P+'government-types-by-year-v3.csv'))]
gw=cc.data[['ISO3','GWcode']].dropna();g2={int(a):b for b,a in zip(gw.ISO3,gw.GWcode)}
g2.update({255:'DEU',260:'DEU',265:'OWID_GDR',300:['AUT','HUN','CZE','SVK','SVN','HRV','BIH'],315:'OWID_CZS',345:'OWID_YGS',344:'HRV',816:'VNM',817:None,678:'YEM',679:'YEM',680:None,730:['KOR','PRK'],347:'XKX',325:'ITA',305:'AUT'})
import bisect
def pop(code,y):
  if isinstance(code,list):return sum(pop(c,y) for c in code)
  d=POP.get(code)
  if not d:return 0
  if y in d:return d[y]
  k=sorted(d);i=min(max(bisect.bisect(k,y),1),len(k)-1);a,b=k[i-1],k[i]
  return d[a]+(d[b]-d[a])*(y-a)/(b-a) if a<=y<=b else d[min(k,key=lambda q:abs(q-y))]
PY=collections.Counter();un=set();typ={}
for c,a,b,t,n in G:
  code=g2.get(c)
  if c==365:code_=lambda y:'OWID_USS' if y<=1991 else 'RUS'
  elif c==345:code_=lambda y:'OWID_YGS' if y<=1991 else 'SRB'
  elif c==315:code_=lambda y:'OWID_CZS'
  else:code_=lambda y,code=code:code
  if not code and c!=365:un.add((n,c));continue
  for y in range(a,b+1):
    q=pop(code_(y),y)
    if c==260 and y<1991:q-=pop('OWID_GDR',y)
    PY[t]+=q;typ[c,y]=t
i2g={}
for c,i in g2.items():
  if isinstance(i,str):i2g.setdefault(i,[]).append(c)
i2g['CZE']=[316,315];i2g['RUS']=[365]
def gov(w,y):
  for c in ([300] if w in('AUT','HUN') and y<=1918 else [])+i2g.get(w,[]):
    if (c,y) in typ:return typ[c,y]
W=collections.Counter();who=collections.defaultdict(list)
for n in N:
  if n['sci']:
    for w in n['w']:
      t=gov(w,n['y']);W[t]+=1/len(n['w']);who[t].append((n['y'],n['n'],w))
if __name__=='__main__':
  print('unmapped',un);print({k:round(v/1e9,2) for k,v in PY.items()});print(W)
  for t in who:
    if t!='Liberal and electoral democracy':print(t,who[t])
  s=sum(W[t]/PY[t] for t in PY);[print(t,round(100*W[t]/PY[t]/s,1),W[t]/PY[t]*1e9) for t in PY]
  import statistics as st,math
  X=[(math.log(GDPc),math.log(OA['top1'][i2[c]]/C[c]['p'])) for c in C if GDP.get(c) and OA['top1'].get(i2[c],0)>0 for GDPc in[st.mean(GDP[c].values())]]
  print('corr',st.correlation(*zip(*X)),len(X))
  L=sorted(((OA['top1'].get(i2[c],0)/C[c]['p']*1e5,C[c]['country']) for c in C if C[c]['p']>1e6),reverse=True);print(L[:25])
  L=sorted(((st.mean(ROY[c].values())/C[c]['p'],C[c]['country']) for c in C if ROY.get(c)),reverse=True);print(L[:20])
  for g in('Muslim','Buddhist','Unaffiliated','Hindu','Other','Christian'):
    v=[r for r in R if r['g']==g];
    for nm,f in(('top1',lambda c:OA['top1'].get(i2[c],0)),('roy',lambda c:st.mean(ROY[c].values()) if ROY.get(c) else 0),('pat',lambda c:st.mean(PAT[c].values()) if PAT.get(c) else 0)):
      T=sum(f(r['code']) for r in v) or 1;print(g,nm,[(r['country'],round(100*f(r['code'])/T)) for r in sorted(v,key=lambda r:-f(r['code']))[:4]])
  print([(n['y'],n['n'],n['cat'],n['b'],n['w']) for n in N if n['y']>=2016 and n['b'] and C[n['b']]['g']!='Christian' ])
  print('nonDem born',[(n['n'],n['b']) for n in N if n['y']>=2016 and n['b'] and C[n['b']]['i']=='Other authoritarian'])
  print('US sci share',sum(n['w'].count('USA')/len(n['w']) for n in N if n['sci'] and n['y']>=2016))
def oe_gov():
  wp={y:sum(pop(c,y) for c in list(POP) if len(c)==3) for y in range(1901,2026)}
  py=collections.defaultdict(collections.Counter)
  for c,a,b,t,n in G:
    for y in range(max(a,1901),b+1):
      code=('OWID_USS' if y<=1991 else 'RUS') if c==365 else ('OWID_YGS' if y<=1991 else 'SRB') if c==345 else g2.get(c)
      if code:py[y][t]+=pop(code,y)-(pop('OWID_GDR',y) if c==260 and y<1991 else 0)
  E=collections.Counter()
  for n in N:
    if n['sci']:
      for t in py[n['y']]:E[t]+=py[n['y']][t]/wp[n['y']]
  return {t:(W[t],E[t],W[t]/E[t]) for t in E}
def oe_today(key,f,attr):
  py={y:collections.Counter() for y in range(1901,2026)}
  for c in C:
    if c in POP:
      for y in py:py[y][C[c][key]]+=pop(c,y)
  O=collections.Counter();E=collections.Counter()
  for n in N:
    if not f(n):continue
    z=[n['b']] if attr=='b' else n['w']
    for c in z:O[C[c][key]]+=1/len(z)
    s=sum(py[n['y']].values())
    for g in py[n['y']]:E[g]+=py[n['y']][g]/s
  return {g:(O[g],E[g],O[g]/E[g]) for g in E}
if __name__=='__main__':
  print('=====')
  for q in(oe_gov(),oe_today('g',lambda n:n['sci'],'w'),oe_today('g',lambda n:not n['org'],'b')):
    s=sum(v[2] for v in q.values());print({k:(round(v[0],1),round(v[1],1),round(v[2],2),round(100*v[2]/s,1)) for k,v in q.items()})
  T=[n for n in N if n['sci'] and any(gov(w,n['y'])=='Fascist and Nazi' for w in n['w'])];print(len(T))
