import sys,math,csv,statistics as st
sys.path.insert(0,'.')
from denom_data import rows
OUT=sys.argv[1]
W,H=1600,1330;INK='#15191E';MUT='#5A636D'
COL=dict(Sunni='#1F78E0',Shia='#0B5D4E',Neither='#929CA5')
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;')
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter, \'Helvetica Neue\', Helvetica, Arial, sans-serif">','<title>Battle Deaths in Muslim-Majority Countries, by Larger Denomination</title>',f'<rect width="{W}" height="{H}" fill="#F7F9FA"/>','<rect x="40" y="0" width="56" height="7" fill="#E0000C"/>']
def tx(x,y,s,t,**a): o.append(f'<text x="{x:g}" y="{y:g}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
def ln(x1,y1,x2,y2,c,w=1,d=''): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>')
halo=dict(paint_order='stroke',stroke='#F7F9FA',stroke_width=4,stroke_linejoin='round')
def dot(x,y,r,rad=6): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad}" fill="{COL[r["g"]]}" stroke="#FFFFFF" stroke-width="1"><title>{esc(r["n"])}: {r["r"]:.2f} battle-related deaths per 100,000 a year; Shia share of Muslims '+(f'{r["lo"]}–{r["hi"]}%' if r['listed'] else 'under 1% or no estimate')+'</title></circle>')
tx(40,50,32,'Battle Deaths in Muslim-Majority Countries, by Larger Denomination',font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,79,18,'Where Sunni or Shia Muslims are the larger group, recent decade',fill=MUT)
# strips
tx(40,124,20,'Each dot is a country',font_weight=700,fill=INK)
tx(40,146,13.5,'Battle-related deaths per 100,000 people a year (log scale). Vertical position within a row has no meaning.',fill=MUT)
ZL,ZR,L,R=230,372,390,1560
X=lambda r:L+(math.log10(r)+3)/5*(R-L)
R_=[('Sunni',172,250,'Sunni larger'),('Shia',430,96,'Shia larger'),('Neither',534,84,'No clear fit')]
Yb=618
for e,l in((-3,'0.001'),(-2,'0.01'),(-1,'0.1'),(0,'1'),(1,'10'),(2,'100')):
  ln(X(10**e),172,X(10**e),Yb,'#DCE2E7');tx(X(10**e),Yb+20,12,l,text_anchor='middle',fill=MUT)
tx((ZL+ZR)/2,Yb+20,12,'None or under 0.001',text_anchor='middle',fill=MUT)
LBL={'SYR','PSE','AFG','SOM','YEM','LBY','SDN','BFA','MLI','NER','NGA','TCD','PAK','TUR','EGY','TJK','KGZ','TUN','ERI','DJI','SAU','DZA','JOR','GIN','BGD','QAT','MRT','IDN','MAR','ARE'}
for g,y0,h,name in R_:
  v=sorted([r for r in rows if r['g']==g],key=lambda r:-r['r'])
  o.append(f'<rect x="{ZL}" y="{y0}" width="{ZR-ZL}" height="{h}" fill="#ECF0F3"/>')
  if g!='Sunni': ln(40,y0-4,R,y0-4,'#CBD3DA')
  o.append(f'<circle cx="46" cy="{y0+h/2-15}" r="6" fill="{COL[g]}"/>')
  tx(60,y0+h/2-10,15,name,font_weight=700,fill=INK);tx(60,y0+h/2+8,12.5,f'{len(v)} countries',fill=MUT)
  x_=[r['r'] for r in v];md,mn=st.median(x_),st.mean(x_)
  if g!='Neither':
    ln(X(md),y0,X(md),y0+h-2,INK,1.6);ln(X(mn),y0,X(mn),y0+h-2,INK,1.6,'5 4')
    d=lambda q:f'{q:.2f}' if q<.1 else f'{q:.1f}'
    if g=='Sunni': tx(X(md)-7,y0+12,12.5,f'Median {d(md)}',text_anchor='end',font_weight=700,fill=INK,**halo);tx(X(mn)-7,y0+12,12.5,f'Mean {d(mn)}',text_anchor='end',font_weight=700,fill=INK,**halo)
    else: tx(X(md)-7,y0+12,12.5,f'Median {d(md)}',text_anchor='end',font_weight=700,fill=INK,**halo);tx(X(mn)+7,y0+12,12.5,f'Mean {d(mn)}',font_weight=700,fill=INK,**halo)
  pos=[r for r in v if r['r']>=.001];zero=[r for r in v if r['r']<.001]
  lanes=[];n=9 if g=='Sunni' else 2
  top=y0+(34 if g=='Sunni' else 38 if g=='Shia' else 28);step=(h-46)/(n-1) if n>2 else 28
  last=[1e9]*n
  for r in pos:
    w=len(r['n'])*6.6+22;x=X(r['r'])
    ks=[k for k in range(n) if last[k]-x>12]
    k=max(range(n),key=lambda k:last[k]-x)
    # first lane with room, cycling to spread
    i=pos.index(r)
    for j in range(n):
      q=(i*4+j)%n
      if last[q]>x+12: k=q;break
    y=top+k*step;dot(x,y,r);tx(x-10,y+4,11.5,r['n'],text_anchor='end',fill=INK,**halo);last[k]=x-w
  c=5
  for i,r in enumerate(sorted(zero,key=lambda r:r['n'])):
    if g=='Sunni': dot(ZL+22+(i%6)*20,y0+94+(i//6)*22,r,5)
    else: dot(ZL+20,y0+h/2,r);tx(ZL+32,y0+h/2+4,11.5,r['n'],fill=INK)
z=sorted(r['n'] for r in rows if r['g']=='Sunni' and r['r']<.001)
tx(40,Yb+46,11.5,'Sunni-larger countries with none or under 0.001: '+', '.join(z[:12])+',',fill=MUT);tx(40,Yb+62,11.5,', '.join(z[12:])+'.',fill=MUT)
# scatter
T0=728
ln(40,T0-24,R,T0-24,'#CBD3DA')
tx(40,T0+8,20,'Does conflict rise with the Shia share?',font_weight=700,fill=INK)
tx(40,T0+30,13.5,'Shia share of Muslims (middle of Pew’s range) against the same death rate',fill=MUT)
SL,SR,ST,SB=112,900,T0+52,T0+392;ZT,ZB=SB+10,SB+52
SX=lambda p:SL+8+p/100*(SR-SL-8);SY=lambda r:SB-(math.log10(r)+3)/5*(SB-ST)
for e,l in((-3,'0.001'),(-2,'0.01'),(-1,'0.1'),(0,'1'),(1,'10'),(2,'100')): ln(SL,SY(10**e),SR,SY(10**e),'#DCE2E7');tx(SL-10,SY(10**e)+4,12,l,text_anchor='end',fill=MUT)
o.append(f'<rect x="{SL}" y="{ZT}" width="{SR-SL}" height="{ZB-ZT}" fill="#ECF0F3"/>');tx(SL-10,(ZT+ZB)/2+4,12,'None',text_anchor='end',fill=MUT)
ln(SX(50),ST,SX(50),ZB,'#AAB4BD',1,'2 4')
for p in(0,25,50,75,100): tx(SX(p),ZB+18,12,f'{p}%',text_anchor='middle',fill=MUT)
tx((SL+SR)/2,ZB+40,13,'Shia share of the Muslim population',text_anchor='middle',font_weight=600,fill=INK)
zp=[]
for r in rows:
  p=(r['lo']+r['hi'])/2;x=SX(p)
  if r['r']>=.001:y=SY(r['r'])
  else:
    y=(ZT+ZB)/2;k=0
    while any(abs(x-a)<8 and abs(y-b)<8 for a,b in zp) and k<40: k+=1;y=(ZT+ZB)/2+((k%5)-2)*8;x=SX(p)+(k//5)*8
    zp.append((x,y))
  if r['lo']!=r['hi'] and r['listed'] and r['hi']-r['lo']>1: ln(SX(r['lo']),y,SX(r['hi']),y,COL[r['g']],1.2)
  dot(x,y,r,5)
  if r['c'] in('IRN','IRQ','AZE','BHR','LBN','YEM','SYR','KWT','AFG','OMN') : 
    w=SX(r['hi'])+7; tx(w,y+4,11.5,r['n'],fill=INK,**halo)
# findings
PX=990
tx(PX,T0+8,20,'What the data shows',font_weight=700,fill=INK)
tx(PX,T0+30,13.5,'Countries by yearly battle deaths per 100,000',fill=MUT)
y=T0+66
for cx,l in((1290,'Low'),(1390,'Moderate'),(1490,'High')): tx(cx,y,12.5,l,text_anchor='middle',font_weight=600,fill=INK)
for cx,l in((1290,'under 0.1'),(1390,'0.1 to 1'),(1490,'over 1')): tx(cx,y+16,11.5,l,text_anchor='middle',fill=MUT)
y+=30
for g,_,_,name in R_:
  ln(PX,y,R,y,'#CBD3DA');v=[r for r in rows if r['g']==g]
  o.append(f'<circle cx="{PX+6}" cy="{y+22}" r="6" fill="{COL[g]}"/>');tx(PX+20,y+27,14,name,font_weight=600,fill=INK)
  for cx,k in((1290,'Low'),(1390,'Moderate'),(1490,'High')): tx(cx,y+27,15,str(sum(r['k']==k for r in v)),text_anchor='middle',font_weight=700,fill=INK)
  y+=42
ln(PX,y,R,y,'#CBD3DA');y+=32
tx(PX,y,15,'No reliable link to denomination',font_weight=700,fill=INK);y+=23
for l in['With only four Shia-larger countries, the gap between the','groups could easily be chance (permutation test, p = 0.38).','Across all 53 countries the correlation with Shia share is','weak (Spearman 0.22, p = 0.11).','','Two wars set the Shia-larger figures: Iraq’s, mostly 2016–17','fighting against Islamic State, and Azerbaijan’s with Armenia','over Nagorno-Karabakh.','','Deaths are counted where they happened. They do not show who','did the killing, or that religion was the reason.']:
  if l: tx(PX,y,13.5,l,fill=INK);y+=19
  else: y+=9
for i,l in enumerate(['Countries over 50% Muslim in 2020. Conflict: battle-related deaths, 2016–2025, state-based and non-state; attacks on civilians alone are not counted. Gaza and West Bank deaths are placed with Palestine.','Shia shares are Pew’s 2009 ranges, which count Alawites and Alevis as Shia; unlisted countries are set at 0–1%. Lebanon is near half and half (45–55% Shia). Oman is about 45% Ibadi and 45% Sunni.']): tx(40,1280+i*17,11.5,l,fill=MUT)
tx(1560,1315,13,'Sources: Pew Research Center, UCDP & US State Department (Oman)',text_anchor='end',font_weight=600,fill=INK)
o.append('</svg>');open(OUT+'.svg','w').write('\n'.join(o))
with open(OUT+'_data.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow('code,country,larger_denomination,shia_share_low_pct,shia_share_high_pct,pew_estimate_listed,battle_related_deaths_2016_2025,deaths_per_100k_per_year,conflict_class'.split(','))
  for r in sorted(rows,key=lambda r:(r['g'],-r['r'])): w.writerow([r['c'],r['n'],r['g'] if r['g']!='Neither' else 'No clear fit',r['lo'],r['hi'],'yes' if r['listed'] else 'no',r['d'],round(r['r'],3),r['k']])
