import sys,pickle,csv,collections;sys.path.insert(0,'.')
from tiers import tier
from relt import W,pew,KEYS
C2I='''USA USA CAN CAN BHM BHS CUB CUB HAI HTI DOM DOM JAM JAM TRI TTO BAR BRB GRN GRD SLU LCA SVG VCT MEX MEX BLZ BLZ GUA GTM HON HND SAL SLV NIC NIC COS CRI PAN PAN COL COL VEN VEN GUY GUY SUR SUR ECU ECU PER PER BRA BRA BOL BOL PAR PRY CHL CHL ARG ARG URU URY UKG GBR IRE IRL NTH NLD BEL BEL LUX LUX FRN FRA SWZ CHE SPN ESP POR PRT GMY DEU GFR DEU POL POL AUS AUT HUN HUN CZE CZE CZR CZE SLO SVK ITA ITA MLT MLT ALB ALB MNG MNE MAC MKD CRO HRV YUG SRB BOS BIH KOS OWID_KOS SLV SVN GRC GRC CYP CYP BUL BGR MLD MDA ROM ROU RUS RUS EST EST LAT LVA LIT LTU UKR UKR BLR BLR ARM ARM GRG GEO AZE AZE FIN FIN SWD SWE NOR NOR DEN DNK ICE ISL CAP CPV STP STP GNB GNB EQG GNQ GAM GMB MLI MLI SEN SEN BEN BEN MAA MRT NIR NER CDI CIV GUI GIN BFO BFA LBR LBR SIE SLE GHA GHA TOG TGO CAO CMR NIG NGA GAB GAB CEN CAF CHA TCD CON COG DRC COD UGA UGA KEN KEN TAZ TZA BUI BDI RWA RWA SOM SOM DJI DJI ETH ETH ERI ERI ANG AGO MZM MOZ ZAM ZMB ZIM ZWE MAW MWI SAF ZAF NAM NAM LES LSO BOT BWA SWA SWZ MAG MDG COM COM MAS MUS SEY SYC MOR MAR ALG DZA TUN TUN LIB LBY SUD SDN IRN IRN TUR TUR IRQ IRQ EGY EGY SYR SYR LEB LBN JOR JOR ISR ISR SAU SAU YEM YEM YAR YEM KUW KWT BAH BHR QAT QAT UAE ARE OMA OMN AFG AFG TKM TKM TAJ TJK KYR KGZ UZB UZB KZK KAZ CHN CHN MON MNG TAW TWN PRK PRK ROK KOR JPN JPN IND IND BHU BTN PAK PAK BNG BGD MYA MMR SRI LKA MAD MDV NEP NPL THI THA CAM KHM LAO LAO DRV VNM MAL MYS SIN SGP BRU BRN PHI PHL INS IDN ETM TLS AUL AUS PNG PNG NEW NZL VAN VUT SOL SLB KIR KIR FIJ FJI TON TON FSM FSM WSM WSM'''.split()
C2I=dict(zip(C2I[::2],C2I[1::2]))
WR=collections.defaultdict(dict)
for (s,n,y),(v,_) in W.items():
  if n in C2I and not (n=='YAR'): WR[C2I[n]][y]=v
def rel(c,y):
  if y<2010 and c in WR:
    yy=[a for a in WR[c] if a<=2005]
    v=WR[c][min(yy or WR[c],key=lambda a:(abs(a-y),a))]
  else: v=pew[c]
  o=sorted(v,key=v.get,reverse=True);return o[0],v[o[0]]*(100 if y<2010 and c in WR else 1),o[1],v[o[1]]*(100 if y<2010 and c in WR else 1)
AL={'Bosnia-Herzegovina':'BIH','Cambodia (Kampuchea)':'KHM','DR Congo (Zaire)':'COD','Ivory Coast':'CIV','Kingdom of eSwatini (Swaziland)':'SWZ','Madagascar (Malagasy)':'MDG','Myanmar (Burma)':'MMR','Russia (Soviet Union)':'RUS','Serbia (Yugoslavia)':'SRB','United States of America':'USA','Yemen (North Yemen)':'YEM','Zimbabwe (Rhodesia)':'ZWE'}
from an import P
N={p['n']:c for c,p in P.items()};iso=lambda n:AL.get(n) or N[n]
ACC={'BEL':0}
PO=collections.defaultdict(dict)
for r in csv.DictReader(open('raw/datasets/population/data/population.csv')):
  k=list(r.values());c='OWID_KOS' if k[1]=='XKX' else k[1]
  if c in P and int(k[2])>=1989: PO[c][int(k[2])]=float(k[3])
def ev():
  m={}
  for r in pickle.load(open('ev.pkl','rb')):
    if r[0]=='3': continue
    if r[11] not in m: m[r[11]]=tier(r[11])
    yield r,m[r[11]],iso(r[6])
if __name__=='__main__':
  miss=[c for c in P if c not in PO];print('no pop',miss,[ (c,min(PO[c])) for c in PO if min(PO[c])>1989],max(max(v) for v in PO.values()))
  T=collections.defaultdict(collections.Counter);CF=collections.defaultdict(collections.Counter);AL_=collections.Counter()
  for r,t,c in ev():
    g=rel(c,r[7])[0];T[g][t]+=r[9];T[g]['all']+=r[9]
    if r[7]>=2012:T[g]['ind12']+=r[9]*(t=='independent');T[g]['all12']+=r[9]
    if t=='independent':CF[g][r[2],r[6]]+=r[9]
  PY=collections.Counter();PY12=collections.Counter()
  for y in range(1989,2026):
    for c in P:
      p=PO[c].get(y) or (P[c]['pop'] if c in miss or c=='PSE' else 0);g=rel(c,y)[0];PY[g]+=p
      if y>=2012:PY12[g]+=p
  for g in sorted(T,key=lambda g:-T[g]['independent']):
    q=T[g];print(g,dict(q),'| /100k/yr ind %.3f all %.3f | 2012+ ind %.3f all %.3f'%tuple(1e5*a for a in(q['independent']/PY[g],q['all']/PY[g],q['ind12']/max(1,PY12[g]),q['all12']/max(1,PY12[g]))),'bn py',PY[g]/1e9)
    print('   ',CF[g].most_common(28))
