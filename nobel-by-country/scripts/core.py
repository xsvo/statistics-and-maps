import json,csv,collections,re,sys
import country_converter as coco,logging;logging.disable(50)
D='raw/';P='../../conflict-and-religion/data/'
R=list(csv.DictReader(open(P+'political-systems-religions-all-deaths-data.csv')))
C={r['code']:r for r in R}
for r in R:r['p']=float(r['population_2020']);r['i']=r['political_system'];r['g']=r['largest_religion']
cc=coco.CountryConverter()
FX={'Scotland':'GBR','Northern Ireland':'GBR','United Kingdom':'GBR','Faroe Islands (Denmark)':'DNK','Guadeloupe, France':'GLP','USA':'USA','the Netherlands':'NLD','East Timor':'TLS'}
def iso(n):return FX.get(n) or cc.convert(n,to='ISO3')
SCI=('Physics','Chemistry','Physiology or Medicine')
BF={'Abdulrazak Gurnah':'TZA','James A. Robinson':'GBR','John M. Martinis':'USA'}
AF={'J. Robin Warren':['AUS'],'Kary B. Mullis':['USA'],'Marie Curie':['FRA'],'Martinus J.G. Veltman':['NLD'],'William Knowles':['USA']}
N=[]
for l in json.load(open(D+'nob.json'))['laureates']:
  for p in l['nobelPrizes']:
    y=int(p['awardYear'])
    if y>2025:continue
    org='orgName' in l;n=(l.get('knownName') or l.get('orgName'))['en'].strip();cat=p['category']['en']
    b=l.get('birth',{}).get('place',{}).get('countryNow',{}).get('en')
    b=None if org else iso(b) if b else BF[n]
    w=sorted({iso(a['countryNow']['en']) for a in p.get('affiliations',[]) if a.get('countryNow',{}).get('en')})
    if not w and cat in SCI:w=AF[n]
    N.append(dict(y=y,n=n,cat=cat,sci=cat in SCI,org=org,b=b,w=w))
WB={}
def wb(f):
  o=collections.defaultdict(dict)
  for r in json.load(open(D+f))[1]:
    if r['value'] is not None and r['countryiso3code'] in C:o[r['countryiso3code']][int(r['date'])]=r['value']
  return o
PAT=wb('wb_IP.PAT.RESD.json');ROY=wb('wb_ROY.json');RES=wb('wb_SP.POP.SCIE.RD.P6.json');GDP=wb('wb_NY.GDP.PCAP.PP.KD.json')
i2={c:cc.convert(c,to='ISO2') for c in C}
OA=json.load(open(D+'oa.json'))
POP=collections.defaultdict(dict)
for r in csv.DictReader(open(D+'pop.csv')):
  y=int(r['year'])
  if 1900<=y<=2025:POP[r['code']][y]=float(r['population_historical'])
def rates(key,since=2016):
  """per group: dict measure -> {group:(total, person-base, rate)}"""
  G=sorted({r[key] for r in R});out={}
  def add(m,val,base):
    T=collections.Counter();B=collections.Counter()
    for c,r in C.items():
      if base(c) is None:continue
      T[r[key]]+=val(c);B[r[key]]+=base(c)
    out[m]={g:(T[g],B[g],T[g]/B[g] if B[g] else None) for g in G}
  p10=lambda c:C[c]['p']*10
  def cnt(f,attr):
    k=collections.Counter()
    for n in N:
      if f(n):
        z=[n['b']] if attr=='b' else n['w']
        for c in z:k[c]+=1/len(z)
    miss=[c for c in k if c not in C]
    if miss:print('MISS',attr,miss)
    return k
  a=cnt(lambda n:n['y']>=2016 and not n['org'],'b');add('nob_all_born',lambda c:a[c],p10)
  b=cnt(lambda n:n['y']>=2016 and n['sci'],'w');add('nob_sci_work',lambda c:b[c],p10)
  s=cnt(lambda n:n['y']>=2016 and n['sci'],'b');add('nob_sci_born',lambda c:s[c],p10)
  long=lambda c:sum(POP[c].values()) if c in POP else None
  A=cnt(lambda n:not n['org'],'b');add('nob_all_born_1901',lambda c:A[c],long)
  S=cnt(lambda n:n['sci'],'w');add('nob_sci_work_1901',lambda c:S[c],long)
  for t in('all','top10','top1'):add('pap_'+t,lambda c:OA[t].get(i2[c],0),p10)
  av=lambda X:(lambda c:sum(X[c].values())/len(X[c])*C[c]['p']) 
  avt=lambda X:(lambda c:sum(X[c].values())/len(X[c]))
  add('patents',avt(PAT),lambda c:C[c]['p'] if PAT.get(c) else None)
  add('royalties',avt(ROY),lambda c:C[c]['p'] if ROY.get(c) else None)
  add('researchers',av(RES),lambda c:C[c]['p'] if RES.get(c) else None)
  return out
def shares(m):
  s=sum(v[2] or 0 for v in m.values());return {g:100*(v[2] or 0)/s for g,v in m.items()}
if __name__=='__main__':
  print(len(N),sum(n['y']>=2016 for n in N))
  print('no pop',[c for c in C if c not in POP])
  for k in('i','g'):
    for m,v in rates(k).items():
      sh=shares(v);print(m);[print('   ',g,round(v[g][0],1),f'{v[g][2]:.3g}' if v[g][2] is not None else None,round(sh[g],1)) for g in sorted(sh,key=lambda g:-sh[g])]
  for nm,X in(('pat',PAT),('roy',ROY)):
    print(nm,'missing',[(r['country'],r['i']) for c,r in C.items() if not X.get(c) and r['p']>8e6])
