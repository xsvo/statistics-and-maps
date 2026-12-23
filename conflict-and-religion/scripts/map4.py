import sys,json,csv,collections,math
sys.path.insert(0,'.')
from an import P,A
from shapely.geometry import Polygon,MultiPolygon,box
from shapely.ops import unary_union
from pyproj import Transformer
OUT=sys.argv[1]
LAB=[('UKR','Ukraine',10,4,'start'),('ETH','Ethiopia',10,4,'start'),('MEX','Mexico',10,4,'start'),('MMR','Myanmar',9,-7,'start'),('RUS','Russia',10,4,'start'),('BRA','Brazil',10,4,'start'),('IND','India',0,-10,'middle'),('NGA','Nigeria',-10,12,'end'),('SYR','Syria',-10,4,'end'),('AFG','Afghanistan',-10,14,'end'),('ISR','Israel',10,4,'start'),('PSE','Palestine',10,-2,'start'),('PAK','Pakistan',-10,4,'end'),('IDN','Indonesia',-10,4,'end'),('KEN','Kenya',2,-10,'middle'),('THA','Thailand',10,4,'start'),('SAU','Saudi Arabia',-10,4,'end'),('LBN','Lebanon',-10,4,'end')]
T=json.load(open('raw/npm/package/countries-50m.json'))
s,t=T['transform']['scale'],T['transform']['translate']
arcs=[]
for a in T['arcs']:
  x=y=0;l=[]
  for d in a: x+=d[0];y+=d[1];l.append((x*s[0]+t[0],y*s[1]+t[1]))
  arcs.append(l)
def ring(r):
  o=[]
  for i in r: p=arcs[i] if i>=0 else arcs[~i][::-1]; o+=p[1:] if o else p
  return o
from shapely.affinity import translate
def unwrap(poly):
  R=[]
  for r in poly:
    o=[];off=0
    for x,y in ring(r):
      if o:
        if x+off-o[-1][0]>180: off-=360
        elif x+off-o[-1][0]<-180: off+=360
      o.append((x+off,y))
    R.append(o)
  q=Polygon(R[0],R[1:]).buffer(0)
  return unary_union([translate(q.intersection(box(k-180,-90,k+180,90)),-k) for k in(-360,0,360)])
rob=Transformer.from_crs(4326,'ESRI:54030',always_xy=True)
C=collections.defaultdict(lambda:[0,0,0]);k={'Konflik negara':0,'Konflik non-negara':1,'Kekerasan sepihak':2}
for r in csv.DictReader(open(A+'korban_negara_tahun.csv')):
  if 2016<=int(r['tahun'])<=2025: C[r['iso3']][k[r['jenis']]]+=float(r['korban'])
C['ISR']=[788,0,896];C['PSE']=[62626,0,0]  # UCDP GED 26.1, split by adm_1 (Gaza Strip, West Bank)
# UCDP codes Gaza and the West Bank inside its "Israel" unit
units={}
missing=[c for c in C if c not in P]; print('in UCDP, not Pew',{c:C[c] for c in missing})
cx=lambda v:0 if v<10 else 1 if v<=50 else 2
cy=lambda v:0 if v<.1 else 1 if v<=1 else 2
D={}
for c,p in P.items():
  d=C.get(c,[0,0,0]); pop=units.get(c,p['pop']); rate=(d[0]+d[1])/pop/10*1e5; ra=sum(d)/pop/10*1e5
  D[c]=dict(n=p['n'],m=p['c'][1],d=int(d[0]+d[1]),pop=pop,rate=rate,x=cx(p['c'][1]),y=cy(rate),yall=cy(ra),ra=ra)
byid={p['id']:c for c,p in P.items() if p['id']>0}
special={'Kosovo':'OWID_KOS','Somaliland':'SOM','N. Cyprus':'CYP'}
G=collections.defaultdict(list);nd={}
for g in T['objects']['countries']['geometries']:
  n=g['properties']['name']
  if n=='Antarctica' or g['type'] not in('Polygon','MultiPolygon'): continue
  c=byid.get(int(g['id'])) if g.get('id') else None
  c=c or special.get(n)
  if not c: c='_'+n
  for poly in ([g['arcs']] if g['type']=='Polygon' else g['arcs']):
    q=unwrap(poly)
    key=c
    if c=='RUS' and box(32,44,36.7,46.3).contains(q): key='UKR'; print('Crimea -> UKR',q.bounds)
    G[key].append(q)
print('no data shapes',sorted(k for k in G if k[0]=='_'))
print('data without shape',[D[c]['n'] for c in D if c not in G])
PAL=[['#F4EBD6','#93CBA3','#0A7B4C'],['#EFAE98','#B98F62','#6C5B2B'],['#CC1B3B','#8F2436','#481019']]
if len(sys.argv)>2: PAL=json.loads(sys.argv[2])
ND='#AEB7BF';BG='#DFE6EB'
W,H=1600,1560
xm=17005833*.96; sc=1520/(2*xm); X0=W/2+0
_,ytop=rob.transform(0,84); Y0=96
def path(g):
  o=[]
  for p in (g.geoms if hasattr(g,'geoms') else [g]):
    if p.geom_type!='Polygon':continue
    for r in [p.exterior]+list(p.interiors):
      xs,ys=rob.transform(*zip(*r.coords)); pts=[]
      for x,y in zip(xs,ys):
        q=(round(X0+(x-0)*sc,1),round(Y0+(ytop-y)*sc,1))
        if not pts or q!=pts[-1]: pts.append(q)
      if len(pts)>3: o.append('M'+'L'.join(f'{a:g},{b:g}' for a,b in pts[:-1])+'Z')
  return ''.join(o)
esc=lambda s:s.replace('&','&amp;')
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter, \'Helvetica Neue\', Helvetica, Arial, sans-serif">',
'<title>Global Muslim Population Share vs. Rate of Violent Conflict</title>',f'<rect width="{W}" height="{H}" fill="{BG}"/>',
'<g id="countries" stroke="#BAC4CC" stroke-width="0.7" stroke-linejoin="round" fill-rule="evenodd">']
for c in sorted(G):
  g=unary_union(G[c]); d=path(g)
  if not d: continue
  if c in D:
    v=D[c]; f=PAL[v['y']][v['x']]; tt=f"{v['n']}: {v['m']:.1f}% Muslim, {v['rate']:.2f} battle-related deaths per 100,000 a year"
  else: f=ND; tt=c[1:]+': no data'
  o.append(f'<path fill="{f}" d="{d}"><title>{esc(tt)}</title></path>')
o.append('</g>')
tx=lambda x,y,s,t,**a:o.append(f'<text x="{x}" y="{y}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
INK='#15191E';MUT='#5A636D'
o.append(f'<rect x="40" y="0" width="56" height="7" fill="#E0000C"/>')
tx(40,50,32,'Global Muslim Population Share vs. Rate of Violent Conflict',font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,79,18,'Bivariate comparison by country, recent decade',fill=MUT)
# legend
bx,by,bw,bh=40,590,300,270
o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#FFFFFF" stroke="#D5DADF"/>')
gx,gy,q=bx+104,by+42,56
tx(bx+16,by+25,13,'Conflict deaths per 100,000 a year',font_weight=600,fill=INK)
for r in range(3):
  yy=gy+(2-r)*q
  for c in range(3): o.append(f'<rect x="{gx+c*q}" y="{yy}" width="{q-2}" height="{q-2}" fill="{PAL[r][c]}" stroke="#BAC4CC" stroke-width="{1 if r+c==0 else 0}"/>')
  tx(gx-10,yy+25,12.5,['Low','Moderate','High'][r],text_anchor='end',font_weight=600,fill=INK)
  tx(gx-10,yy+40,11.5,['<0.1','0.1–1','>1'][r].replace('<','&lt;').replace('&lt;','‹') if 0 else ['under 0.1','0.1 to 1','over 1'][r],text_anchor='end',fill=MUT)
for c in range(3):
  tx(gx+c*q+27,gy+3*q+14,12.5,['Low','Mod.','High'][c],text_anchor='middle',font_weight=600,fill=INK)
  tx(gx+c*q+27,gy+3*q+28,11.5,['under 10%','10–50%','over 50%'][c] if 0 else ['<10%','10–50%','>50%'][c].replace('<','\u003c') ,text_anchor='middle',fill=MUT)
tx(gx+3*q/2-1,gy+3*q+48,13,'Muslim share of population',text_anchor='middle',font_weight=600,fill=INK)
o[-1]=o[-1]
o.append(f'<rect x="{1560-68}" y="848" width="12" height="12" fill="{ND}"/>');tx(1560,858.5,11.5,'No data',text_anchor='end',fill=MUT)
from stats import stats
S_=stats(D,P)
ln=lambda x1,y1,x2,y2,c,w=1,d='':o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>')
o.append('<rect x="0" y="890" width="1600" height="670" fill="#F7F9FA"/>')
CY=926
tx(40,CY,20,'Each dot is a country',font_weight=700,fill=INK)
tx(40,CY+22,13.5,'Battle-related deaths per 100,000 people a year (log scale). Crowded dots at the bottom are nudged sideways.',fill=MUT)
L0,R0,TT,BB=112,1010,972,1308; ZT,ZB=1318,1420
X=lambda m:L0+m/100*(R0-L0)
Y=lambda r:BB-(math.log10(r)+3)/5*(BB-TT)
for e,l in((-3,'0.001'),(-2,'0.01'),(-1,'0.1'),(0,'1'),(1,'10'),(2,'100')):
  ln(L0,Y(10**e),R0,Y(10**e),'#DCE2E7'); tx(L0-10,Y(10**e)+4,12,l,text_anchor='end',fill=MUT)
o.append(f'<rect x="{L0}" y="{ZT}" width="{R0-L0}" height="{ZB-ZT}" fill="#ECF0F3"/>')
tx(L0-10,ZT+35,12,'None or',text_anchor='end',fill=MUT);tx(L0-10,ZT+50,12,'under 0.001',text_anchor='end',fill=MUT)
for m in(10,50): ln(X(m),TT,X(m),ZB,'#AAB4BD',1,'2 4')
for m in(0,10,25,50,75,100): tx(round(X(m),1),ZB+18,12,f'{m}%',text_anchor='middle',fill=MUT)
tx((L0+R0)/2,ZB+40,13,'Muslim share of population',text_anchor='middle',font_weight=600,fill=INK)
pts={};placed=[]
for c,v in sorted(D.items(),key=lambda q:(q[1]['m'],q[0])):
  x=X(v['m'])
  if v['rate']>=.001: pts[c]=(x,Y(v['rate']));continue
  best=None
  for dx in range(0,120,2):
    for sx in((0,) if dx==0 else (dx,-dx)):
      if x+sx<L0+5 or x+sx>R0-5: continue
      for dy in range(0,45,2):
        for sg in(1,-1):
          p=(x+sx,(ZT+ZB)/2+sg*dy)
          if all((p[0]-a)**2+(p[1]-b)**2>=56 for a,b in placed): best=p;break
        if best:break
      if best:break
    if best:break
  placed.append(best);pts[c]=best
for c,(x,y) in pts.items():
  v=D[c]
  o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{5.5 if v["rate"]>=.001 else 3.6}" fill="{PAL[v["y"]][v["x"]]}" stroke="#7D8891" stroke-width="0.8"><title>{esc(v["n"])}: {v["m"]:.1f}% Muslim, {v["rate"]:.2f} deaths per 100,000 a year</title></circle>')
halo=dict(paint_order='stroke',stroke='#F7F9FA',stroke_width=4,stroke_linejoin='round')
ym,yw=Y(S_['mean']),Y(S_['world'])
ln(L0,ym,R0,ym,INK,1.4);ln(L0,yw,R0,yw,INK,1.4,'6 4')
mx=X(64)
tx(mx,round(ym-7,1),12.5,f"Mean of countries {S_['mean']:.1f}",font_weight=700,fill=INK,**halo)
tx(mx,round(yw+17,1),12.5,f"World average, per person {S_['world']:.1f}",font_weight=700,fill=INK,**halo)
yz=(ZT+ZB)/2
ln(X(50),yz,X(50)+0,yz,INK)
tx(X(55),ZT+17,12.5,f"Median country: {S_['median']:.0f}",font_weight=700,fill=INK,**halo)
tx(X(55),ZT+33,12,f"{S_['zero']} of {S_['n']} recorded no battle deaths",fill=MUT,**halo)
for c,n,dx,dy,an in LAB:
  x,y=pts[c]; tx(round(x+dx,1),round(y+dy,1),11.5,n,text_anchor=an,fill=INK,**halo)
# right panel
PX,PR=1080,1560
tx(PX,CY,20,'Share of world conflict deaths',font_weight=700,fill=INK)
tx(PX,CY+22,13.5,'Countries grouped by Muslim share of population',fill=MUT)
yy=986
for g,(nm,x) in zip(S_['g'],(('Low Muslim share, under 10%',0),('Moderate, 10–50%',1),('High, over 50%',2))):
  tx(PX,yy,14,nm,font_weight=600,fill=INK);tx(PR,yy,12.5,f"{g['n']} countries",text_anchor='end',fill=MUT)
  for i,(l,v,col) in enumerate((('People',g['pop'],'#A9B3BC'),('Conflict deaths',g['deaths'],INK))):
    by_=yy+14+i*24
    tx(PX,by_+13,12.5,l,fill=MUT);o.append(f'<rect x="{PX+106}" y="{by_}" width="{v*5:.1f}" height="17" fill="{col}"/>')
    tx(round(PX+106+v*5+8,1),by_+13,12.5,f'{v:.0f}%',font_weight=600,fill=INK)
  md=g['median']; tx(PX,yy+80,12.5,f"Deaths per 100,000 a year: mean {g['mean']:.1f}, median {'0' if md==0 else f'{md:.2f}'}",fill=MUT)
  yy+=128
two=sum(t[0] for g in S_['g'] for t in g['top'] if t[1] in('Ukraine','Ethiopia'))
ln(PX,yy-14,PR,yy-14,'#CBD3DA')
tx(PX,yy+8,12.5,f'Ukraine and Ethiopia alone account for {two:.0f}% of all deaths.',fill=INK)
tx(PX,yy+26,12.5,'The pattern is a comparison, not evidence of cause.',fill=INK)
for i,l in enumerate(['Muslim share: 2020. Conflict: battle-related deaths, 2016–2025, state-based and non-state; attacks on civilians alone are not counted. Rates are yearly averages.','UCDP records Gaza and the West Bank under Israel; here those deaths are placed with Palestine, by the location UCDP gives for each event.']): tx(40,1512+i*17,11.5,l,fill=MUT)
tx(1560,1529,13,'Sources: Pew Research Center & UCDP',text_anchor='end',font_weight=600,fill=INK)
o.append('</svg>')
S='\n'.join(o).replace('><10%<','>&lt;10%<').replace('>>50%<','>&gt;50%<')
open(OUT+'.svg','w').write(S)
with open(OUT+'_data.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow('code,country,muslim_share_2020_pct,battle_related_deaths_2016_2025,population_2020_used,deaths_per_100k_per_year,muslim_class,conflict_class'.split(','))
  L=['Low','Moderate','High']
  for c in sorted(D): v=D[c];w.writerow([c.replace('OWID_KOS','XKX'),v['n'],v['m'],v['d'],v['pop'],round(v['rate'],3),L[v['x']],L[v['y']]])
if __name__=='__main__':
  B=collections.defaultdict(list)
  for c,v in D.items(): B[v['y'],v['x']].append((round(v['rate'],2),v['n']))
  for q in sorted(B,reverse=True): print(q,len(B[q]),sorted(B[q],reverse=True)[:32])
  print('changes if one-sided added',[(v['n'],round(v['rate'],2),round(v['ra'],2)) for v in D.values() if v['y']!=v['yall']])
