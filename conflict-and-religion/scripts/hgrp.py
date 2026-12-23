import sys,re;sys.path.insert(0,'.')
from hist import ev,rel,PO,P,collections
from tiers import tier,part
_m={}
def st(s):   # strict: every named source independent -> 'I'; any party named too -> 'M'
  if s not in _m:
    t=tier(s)
    if t=='independent':
      ts={part(p) for p in re.split(r'[;,\n/|]| and (?!Bosnian)| & ',s.replace('\r','\n'))}
      t='mixed' if 'P' in ts else 'independent'
    _m[s]=t
  return _m[s]
def name(r):
  t,cid,cn,dy,a,b,c,y=r[:8];x=cn+' '+dy
  H=lambda *k:any(q in x for q in k)
  if H('Russia - Ukraine','Novorossiya','Donetsk','Lugansk','Ukraine: '):return 'Russia–Ukraine war (2014–)'
  if c=='Mexico' and t=='2':return 'Mexican cartel wars'
  if c=='Brazil' and t=='2':return 'Brazilian gang wars'
  if H('Iran - Israel','Israel - Iran'):return 'Iran–Israel conflict'
  if H('Israel: Palestine','Fatah','Hamas'):return 'Israeli–Palestinian conflict'
  if H('Kurdistan') and 'Turkey' in cn:return 'Turkey–PKK conflict'
  if H('Southern Lebanon','Lebanon - ','Hezbollah') and c in('Israel','Lebanon'):return 'Israel–Lebanon conflict'
  if c=='Syria' and y>=2011:return 'Syrian war (2011–)'
  if c=='Afghanistan':return 'Afghan civil wars (1989–2001)' if y<2001 or (y==2001 and 'United States' not in x and 'Taleban' not in b) else 'Afghanistan war (2001–)'
  if c=='Iraq':return 'Iraq conflicts (1989–2002)' if y<2003 else 'Iraq war and insurgency (2003–)'
  if c=='Kuwait' or H('Iraq - Kuwait'):return 'Gulf War (1990–91)'
  if 'Yemen' in c:return 'Yemen conflicts (1989–2013)' if y<2014 else 'Yemen war (2014–)'
  if c=='Sudan':return 'Sudan war (2023–)' if y>=2023 and H('Sudan: Government') else 'Sudan: Darfur, south and communal'
  if c=='Somalia':return 'Somali civil war'
  if c=='Pakistan':return 'Pakistan insurgencies'
  if c=='Bosnia-Herzegovina':return 'Bosnian war (1992–95)'
  if c=='Croatia' or (c=='Serbia (Yugoslavia)' and y<1993):return 'Croatian war (1991–95)'
  if 'Yugoslavia' in c or H('Kosovo'):return 'Kosovo war (1998–99)'
  if H('Eritrea - Ethiopia','Ethiopia - Eritrea'):return 'Eritrea–Ethiopia war (1998–2000)'
  if c in('Ethiopia','Eritrea'):
    if c=='Ethiopia' and 2020<=y<=2022 and (H('TPLF') and cn=='Ethiopia: Government'):return 'Tigray war (2020–22)'
    if y<=1991:return 'Ethiopian civil war (to 1991)'
    return 'Ethiopia: other conflicts'
  if 'DR Congo' in c:return 'DR Congo wars'
  if c=='Angola':return 'Angolan civil war (to 2002)' if H('Angola: Government') else 'Other: Angola'
  if c=='Colombia':return 'Colombian conflict'
  if c=='Burundi':return 'Burundian civil war'
  if c=='Rwanda':return 'Rwandan civil war'
  if c=='Congo':return 'Congo-Brazzaville civil wars'
  if c=='South Sudan':return 'South Sudan civil war'
  if c=='Central African Republic':return 'Central African Republic conflict'
  if c=='Philippines':return 'Philippine insurgencies'
  if c in('Mali','Burkina Faso','Niger'):return 'Sahel insurgencies'
  if c=='Nigeria':
    return 'Boko Haram insurgency' if y>=2009 and H('Nigeria: Government','Islamic State','Boko') else 'Nigerian communal conflicts'
  if c in('Chad','Cameroon') and H('Islamic State','Nigeria'):return 'Boko Haram insurgency'
  if H('Chechnya','Chechen'):return 'Chechen wars'
  if H('Caucasus Emirate') or (c.startswith('Russia') and H('Islamic State')):return 'North Caucasus insurgency'
  if H('Nagorno','Artsakh','Armenia - Azer'):return 'Nagorno-Karabakh wars'
  if c=='Algeria':return 'Algerian civil war and after'
  if c=='Libya':return 'Libyan civil wars'
  if c=='Tajikistan':return 'Tajik civil war'
  if c=='Sierra Leone':return 'Sierra Leone civil war'
  if c=='Liberia':return 'Liberian civil wars'
  if c=='Guinea-Bissau':return 'Guinea-Bissau civil war'
  if c=='Mozambique':return 'Mozambican civil war' if y<=1992 else ('Cabo Delgado insurgency' if H('Islamic State','Ahlu') else 'Mozambique: RENAMO clashes')
  if c=='Uganda':return 'Ugandan insurgencies'
  if c=='Sri Lanka':return 'Sri Lankan civil war'
  if c.startswith('Myanmar'):return 'Myanmar: post-2021 civil war' if y>=2021 and H('Burma): Government') else 'Myanmar: ethnic conflicts'
  if c.startswith('Cambodia') and y<2000:return 'Cambodian civil war'
  if H('Cambodia (Kampuchea) - Thailand'):return 'Cambodia–Thailand clashes'
  if c=='Thailand' and H('Patani'):return 'Southern Thailand insurgency'
  if c=='Laos':return 'Laos insurgency'
  if c=='India':
    if H('Kashmir','India - Pakistan'):return 'Kashmir conflict'
    if H('India: Government'):return 'Naxalite–Maoist insurgency'
    if H('Khalistan'):return 'Punjab insurgency'
    if H('Hindus','China'):return 'Other: India'
    if H('India: Islamic State'):return 'Kashmir conflict'
    return 'Northeast India conflicts'
  if c=='Nepal':return 'Nepalese civil war'
  if c=='Indonesia':return 'Indonesia: Aceh, Timor and communal'
  if c=='Haiti':return 'Haiti gang violence'
  if c=='Kenya':return 'Kenya: communal and al-Shabaab'
  if c=='China':return 'Xinjiang conflict' if H('East Turkestan') else 'Other: China'
  return 'Other: '+re.sub(r' \(.*','',c)
def rows():
  for r,t,c in ev(): yield r,st(r[11]),c,rel(c,r[7])[0],name(r)
if __name__=='__main__':
  T=collections.defaultdict(collections.Counter);G=collections.defaultdict(collections.Counter);A=collections.Counter()
  for r,t,c,g,n in rows():
    T[g][t]+=r[9];T[g]['all']+=r[9];A[g,n]+=r[9]
    if t=='independent':G[g][n]+=r[9]; T[g]['i12']+=r[9]*(r[7]>=2012)
    T[g]['a12']+=r[9]*(r[7]>=2012)
  for g in T:
    print('\n',g,dict(T[g]));print([(n,v,A[g,n]) for n,v in G[g].most_common(26)])
    print('  big in all, not strict:',[(n,v,G[g][n]) for (gg,n),v in A.most_common(60) if gg==g and G[g][n]<v*.25])
