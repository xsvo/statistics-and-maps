import re,pickle,collections
# independent: monitors, UN bodies, NGOs, press, academics, courts, named-victim projects, witnesses, medical staff
IND=r"""sohr|syrian observatory|\bvdc\b|\bshrc\b|\bsnhr\b|airwars|mediazona|poteru|warspotting|ua ?losses|memorybook|book of remembrance|book of the dead|shireen|\bun\b|u\.n\.|united nations|monus|unama|unami|unmis|unhcr|unicef|ocha|ohchr|unitad|\bicrc\b|red cross|red crescent|\bhrw\b|human rights|amnesty|oxfam|\bmsf\b|aid |relief worker|humanitarian|\bngo|witness|resident|villager|local people|locals|local sources|civilians?\b|survivor|relatives|famil(y|ies)|doctor|hospital|medic|morgue|nurse|health worker|de waal|professor|researcher|analyst|academic|expert|institute|crisis group|crisis ?watch|kivu security|insec|satp|btselem|b'tselem|\bpchr|al-haq|al mezan|aapp|acjps|cimp|cide-ppd|noche y niebla|cinep|cerac|justice in mexico|stratfor|lantia|report(er|s|ing from)|journalist|correspondent|newspaper|\bnews\b|press|times|post\b|bbc|\bafp\b|reuters|\bap\b|xinhua|\befe\b|\bcnn|milenio|reforma|el crimen|el sol|el universal|el heraldo|zeta|proceso|borderland|la jornada|entre semana|blog|fogo cruzado|radio okapi|waha|critical threats|\bisw\b|acled|iraq body count|\bibc\b|church|priest|bishop|missionar|diplomat|tribunal|icty|ictr|court|commission internationale|commission of inquiry|truth|\bictj|monitor|activist|observer|community leader|elder|traditional|chief of the village|village chief|imam|waci?ha|zagazola|21yyte|osint|satellite|footage|mvon|daily|magazine|media|euromaidan|liveuamap|conflict intelligence|drug violence|trial record|lowrey|student|driver|passenger|miners?\b|fishermen|traders?|farmers?|unitaid|human right|watchdog|unmiss|unamid|amisom human|minusma|minusca|society|association|network|centre|center\b|committee|campaign|citizen"""
IND=re.compile(IND.replace('\n',''),re.I)
PARTY=re.compile(r"""spokes|marshal|berhanu jula|military|\barm(y|ies)|police|minist|\bmod\b|government|\bgov\b|govt|official|authorit|officer|commander|general staff|defen[cs]e|president|governor|mayor|general\b|colonel|\bcol\b|\bgen\b|captain|major\b|\bsecurity|soldier|troops|navy|air force|coalition|isaf|nato|state (radio|media|tv|news)|radio|wafa|sana\b|rebel|taleban|taliban|insurgent|militant|guerr|\btdf\b|tplf|endf|unita|uifsa|islamic state|\bis\b|isis|isil|amaq|jnim|al.?shabaab|shabaab|hamas|hezbollah|houthi|huthi|ansar|\bpkk\b|hpg|ypg|sdf|\bpuk\b|kdp|ltte|tamilnet|spla|splm|\bsla\b|\bjem\b|farc|\beln\b|\bnpa\b|milf|mnlf|people.?s defen|\bpdf\b|knu|kia\b|aa\b|arakan|fama|fardc|updf|kabila|usc\b|sesnsp|secretariat|prosecutor|attorney|fiscal|pentagon|centcom|idf|israeli|council|parliament|deputy|\bmp\b|senator|angop|tass|interfax|fsb|intelligence|administration|adviser|advisor|leader|kremlin|white house|state department|communique|statement|dpr|lpr|embassy|leaflet|both sides|claim""",re.I)
FORCE=re.compile(r"^\W*(human rights ministry|official news|military (press|report|media)|army (press|news|media)|(israeli|afghan|iraqi|syrian|turkish) (press|media)|.*(ministry|army|military|police|government|official|rebel|taleban|houthi)[ -](press|news|media|run|report|tv|radio)[^,;/\n]*)$",re.I)
OV_I=re.compile(r"kivu security tracker|lantia|crisis ?watch|^icg$|^ai$|\beepa\b|\beppa\b|tghat|far eastern economic|medecins sans|south asia terrorism|^who\b|^iom\b|a refugee|independent (estimates|afghan sources|international)|cabo ligado|carta de mo|infobae|la silla rota|folha|^g1$|portal |zero hora|bahia190|di[aá]rio|jornal|notic|not[ií]cia|carlos britto|bodrderland|la cr[oó]nica|cartel insider|sudo ?\(uk\)|fallen heroes of ukraine|fallenukraineheroes|ukraine weapons tracker|dawn website|^pti$|al arabiya|new vision|alex perry|portuguese news agency|balkan battlegrounds|u\.?n\.? estimate|u\.n\. secretary|^rp50$|militarnyi|frontelligence|joint monitoring|darfur bar|^cnc$",re.I)
OV_P=re.compile(r"cnlg|cngl|government memorial|commission for the memorial|memorial commission|genocide memorial centre|state television|palestine tv|shield forces|^the joint force|^saba$|cjtf|ecomog|rcd sources|serxwebun|supporters$|^fano$|gunman|berhanu jula|cide-ppd|kurdish news network|euromaidan|reporting from ukraine|president of mariupol|mariupol|morgue$|deputy head of the (?!un)|state sources|human rights ministr|army source|official source|military (report|sources?|press)|police (report|sources?)|government (report|sources?)|security (report|sources?)|(rebel|taleban|taliban|unita|tribal militia) (report|sources?|radio)|zagazola|afghan islamic press|military news",re.I)
def part(p):
  p=p.strip()
  if not p or p.upper() in('NA','N/A','AGGREGATION EVENT','UNKNOWN','-','NONE'): return None
  if OV_P.search(p): return 'P'
  if OV_I.search(p): return 'I'
  if re.search(r'health minist|ministry of health|human rights minist|press (office|service|secretary|release|center|centre|officer)|media (office|wing)|state (news|media|press)|medical (service|corps) of|human rights ombud|ombudsman|commissioner',p,re.I): return 'P'
  if re.match(r'^(the )?(un|unama|unhcr|icrc|hrw|ocha|ohchr|nato human)\b.*(official|spokes|source|report|staff|commission|mission|envoy|chief)?',p,re.I): return 'I'
  if re.search(r'\b(human rights watch|amnesty|red cross|united nations|u\.n\.|un (official|spokes|peace|mission|team|high)|aid (official|worker|agenc)|hospital|medical|rights (group|activ|org)|sohr|vdc)\b',p,re.I): return 'I'
  ps=bool(PARTY.search(p)); i=bool(IND.search(p))
  if ps: return 'P'
  if i: return 'I'
  return 'O'
def tier(s):
  if 'Mariupol Television' in s: return 'party'
  t={part(p) for p in re.split(r'[;,\n/|]| and (?!Bosnian)| & ',s.replace('\r','\n'))}-{None}
  if not t: return 'unnamed'
  if 'I' in t: return 'independent'
  if 'O' in t: return 'other'
  return 'party'
if __name__=='__main__':
  R=[r for r in pickle.load(open('ev.pkl','rb')) if r[0]!='3']
  memo={};C=collections.Counter();E=collections.defaultdict(collections.Counter);Q=collections.defaultdict(collections.Counter)
  for r in R:
    t=memo.setdefault(r[11],tier(r[11]) if r[11] not in memo else None);C[t]+=r[9];E[t][r[11].strip()[:100]]+=r[9];Q[r[6]][t]+=r[9]
  print(C)
  for t in('other','independent','party'): print('##',t);print([(v,k) for k,v in E[t].most_common(130 if t=='other' else 90)])
  for c,q in sorted(Q.items(),key=lambda x:-sum(x[1].values()))[:45]: print(c,dict(q))
