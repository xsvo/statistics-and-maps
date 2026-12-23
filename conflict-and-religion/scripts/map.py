import sys,json,csv,collections,math
sys.path.insert(0,'.')
from an import P,A
from shapely.geometry import Polygon,MultiPolygon,box
from shapely.ops import unary_union
from pyproj import Transformer
OUT=sys.argv[1]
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
ND='#D3D7DB';BG='#F0F3F5'
W,H=1600,900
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
'<g id="countries" stroke="#FFFFFF" stroke-width="0.7" stroke-linejoin="round" fill-rule="evenodd">']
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
o.append(f'<rect x="40" y="0" width="56" height="7" fill="#CC1B3B"/>')
tx(40,50,32,'Global Muslim Population Share vs. Rate of Violent Conflict',font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,79,18,'Bivariate comparison by country, recent decade',fill=MUT)
# legend
bx,by,bw,bh=40,590,300,270
o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#FFFFFF" stroke="#D5DADF"/>')
gx,gy,q=bx+104,by+42,56
tx(bx+16,by+25,13,'Conflict deaths per 100,000 a year',font_weight=600,fill=INK)
for r in range(3):
  yy=gy+(2-r)*q
  for c in range(3): o.append(f'<rect x="{gx+c*q}" y="{yy}" width="{q-2}" height="{q-2}" fill="{PAL[r][c]}"/>')
  tx(gx-10,yy+25,12.5,['Low','Moderate','High'][r],text_anchor='end',font_weight=600,fill=INK)
  tx(gx-10,yy+40,11.5,['<0.1','0.1–1','>1'][r].replace('<','&lt;').replace('&lt;','‹') if 0 else ['under 0.1','0.1 to 1','over 1'][r],text_anchor='end',fill=MUT)
for c in range(3):
  tx(gx+c*q+27,gy+3*q+14,12.5,['Low','Mod.','High'][c],text_anchor='middle',font_weight=600,fill=INK)
  tx(gx+c*q+27,gy+3*q+28,11.5,['under 10%','10–50%','over 50%'][c] if 0 else ['<10%','10–50%','>50%'][c].replace('<','\u003c') ,text_anchor='middle',fill=MUT)
tx(gx+3*q/2-1,gy+3*q+48,13,'Muslim share of population',text_anchor='middle',font_weight=600,fill=INK)
o[-1]=o[-1]
tx(1560,858,13,'Sources: Pew Research Center & UCDP',text_anchor='end',font_weight=600,fill=INK)
for i,l in enumerate(['Muslim share: 2020. Conflict: average yearly battle-related deaths, 2016–2025,','state-based and non-state; attacks on civilians alone are not counted.','UCDP counts Gaza and the West Bank with Israel; both areas show that joint rate.']): tx(1560,802+i*17,11.5,l,text_anchor='end',fill=MUT)
o.append(f'<rect x="{1560-68}" y="773" width="12" height="12" fill="{ND}"/>');tx(1560,783.5,11.5,'No data',text_anchor='end',fill=MUT)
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
