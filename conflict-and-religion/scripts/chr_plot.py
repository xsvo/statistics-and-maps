import sys,math,csv,statistics as st,textwrap
sys.path.insert(0,'.')
from chr_data import rows,N
OUT=sys.argv[1]
W,H=1600,1290;INK='#15191E';MUT='#5A636D'
COL=dict(Catholic='#7A3DB8',Protestant='#D97C00',Orthodox='#0E7490')
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;')
T='Battle Deaths in Christian-Majority Countries, by Larger Denomination'
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter, \'Helvetica Neue\', Helvetica, Arial, sans-serif">',f'<title>{T}</title>',f'<rect width="{W}" height="{H}" fill="#F7F9FA"/>','<rect x="40" y="0" width="56" height="7" fill="#E0000C"/>']
def tx(x,y,s,t,**a): o.append(f'<text x="{x:g}" y="{y:g}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
def ln(x1,y1,x2,y2,c,w=1,d=''): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>')
halo=dict(paint_order='stroke',stroke='#F7F9FA',stroke_width=4,stroke_linejoin='round')
def dot(x,y,r,rad=6):
  c=COL[r['g']];s=r['s'];nr=r['near']
  o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad-1 if nr else rad}" fill="{"#F7F9FA" if nr else c}" stroke="{c if nr else "#FFFFFF"}" stroke-width="{2.2 if nr else 1}"><title>{esc(r["n"])}: {r["r"]:.2f} battle-related deaths per 100,000 a year; {s[0]}% Catholic, {s[1]}% Protestant, {s[2]}% Orthodox (2010)</title></circle>')
tx(40,50,32,T,font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,79,18,'Where Catholics, Protestants or Orthodox Christians are the largest group, recent decade',fill=MUT)
tx(40,124,20,'Each dot is a country',font_weight=700,fill=INK)
tx(40,146,13.5,'Battle-related deaths per 100,000 people a year (log scale). Vertical position within a row has no meaning. Hollow dots: the two largest groups are nearly even.',fill=MUT)
ZL,ZR,L,R=200,382,400,1560
X=lambda r:L+(math.log10(r)+3)/5*(R-L)
Yb=700
R_=[('Catholic',172,234),('Protestant',414,148),('Orthodox',570,122)]
for e,l in((-3,'0.001'),(-2,'0.01'),(-1,'0.1'),(0,'1'),(1,'10'),(2,'100')): ln(X(10**e),172,X(10**e),Yb,'#DCE2E7');tx(X(10**e),Yb+20,12,l,text_anchor='middle',fill=MUT)
tx((ZL+ZR)/2-14,Yb+20,12,'None or under 0.001',text_anchor='middle',fill=MUT)
S={}
for g,y0,h in R_:
  v=sorted([r for r in rows if r['g']==g],key=lambda r:-r['r'])
  mn=st.mean(r['r'] for r in v);md=st.median(r['r'] for r in v);pl=sum(r['d'] for r in v)/sum(r['pop'] for r in v)*1e4
  S[g]=(v,md,mn,pl)
  o.append(f'<rect x="{ZL}" y="{y0}" width="{ZR-ZL}" height="{h}" fill="#ECF0F3"/>')
  if g!='Catholic': ln(40,y0-4,R,y0-4,'#CBD3DA')
  o.append(f'<circle cx="46" cy="{y0+h/2-15}" r="6" fill="{COL[g]}"/>');tx(60,y0+h/2-10,15,g,font_weight=700,fill=INK);tx(60,y0+h/2+8,12.5,f'{len(v)} countries',fill=MUT)
  ln(X(mn),y0,X(mn),y0+h-2,INK,1.6,'5 4');tx(X(mn)-7,y0+13,12.5,f'Mean {mn:.1f}',text_anchor='end',font_weight=700,fill=INK,**halo)
  tx(ZL+10,y0+16,12.5,f'Median {md:.0f}',font_weight=700,fill=INK)
  pos=[r for r in v if r['r']>=.001];zero=sorted([r for r in v if r['r']<.001],key=lambda r:(r['near'],r['n']))
  n=max(2,int((h-40)/24)+1);top=y0+30;step=(h-44)/(n-1);last=[1e9]*n
  for i,r in enumerate(pos):
    x=X(r['r']);k=max(range(n),key=lambda k:last[k]-x)
    for j in range(n):
      q=(i*3+j)%n
      if last[q]>x+12:k=q;break
    y=top+k*step;dot(x,y,r)
    w=len(r['n'])*6.6+22
    if x-w<L-6: tx(x+10,y+4,11.5,r['n'],fill=INK,**halo)
    else: tx(x-10,y+4,11.5,r['n'],text_anchor='end',fill=INK,**halo)
    last[k]=x-w
  for i,r in enumerate(zero): dot(ZL+16+(i%9)*18.5,y0+38+(i//9)*20,r,5)
y=Yb+48
tx(40,y,12.5,'Countries with none or under 0.001',font_weight=600,fill=INK);y+=18
for g in N:
  z=', '.join(sorted(r['n'].replace(' (country)','') for r in S[g][0] if r['r']<.001))
  for l in textwrap.wrap(f'{g}: {z}.',250): tx(40,y,11.5,l,fill=MUT);y+=16
T0=y+34
ln(40,T0-26,R,T0-26,'#CBD3DA')
tx(40,T0+8,20,'How the groups compare',font_weight=700,fill=INK)
tx(40,T0+30,13.5,'Countries by conflict level, and battle deaths per 100,000 people a year',fill=MUT)
cols=[(290,'Low','under 0.1'),(380,'Moderate','0.1 to 1'),(470,'High','over 1'),(580,'Median','country'),(680,'Mean','of countries'),(800,'Whole group','all people')]
y=T0+66
for cx,a,b in cols: tx(cx,y,12.5,a,text_anchor='middle',font_weight=600,fill=INK);tx(cx,y+16,11.5,b,text_anchor='middle',fill=MUT)
y+=30
for g in N:
  v,md,mn,pl=S[g];ln(40,y,870,y,'#CBD3DA')
  o.append(f'<circle cx="46" cy="{y+22}" r="6" fill="{COL[g]}"/>');tx(60,y+27,14,g,font_weight=600,fill=INK)
  for (cx,_,_),t in zip(cols,[sum(r['k']==k for r in v) for k in('Low','Moderate','High')]+[f'{md:.0f}',f'{mn:.1f}',f'{pl:.1f}']): tx(cx,y+27,15,str(t),text_anchor='middle',font_weight=700,fill=INK)
  y+=42
ln(40,y,870,y,'#CBD3DA')
nr=sorted(r['n'] for r in rows if r['near'])
y+=24
for l in textwrap.wrap('Nearly even, counted with the larger group: '+', '.join(nr)+'.',135): tx(40,y,11.5,l,fill=MUT);y+=16
endL=y
PX=960;y=T0+8
tx(PX,y,20,'What the data shows',font_weight=700,fill=INK);y+=30
for l in FIND if 'FIND' in globals() else ['Most countries in every group had almost no battle deaths, and','the median is zero in all three. The spread of rates does not','differ reliably between the groups (permutation test, p = 0.43).','','Orthodox countries have by far the highest rate for the whole','group. Ukraine and Ethiopia account for 98% of those deaths.','','Mexico accounts for 70% of deaths in the Catholic group, and DR','Congo for 78% in the Protestant group. DR Congo is almost evenly','split, 50% Protestant to 49% Catholic among its Christians.','','Deaths are counted where they happened. They do not show who','did the killing, or that religion was the reason.']:
  if l: tx(PX,y,13.5,l,fill=INK);y+=19
  else: y+=9
F=max(y,endL)+26
for i,l in enumerate(['Countries and territories over 50% Christian in 2020. Conflict: battle-related deaths, 2016–2025, state-based and non-state; attacks on civilians alone are not counted.','Denominations: Pew’s 2010 estimates. Protestant includes Anglican and independent churches. Orthodox includes Oriental Orthodox churches, such as those of Ethiopia and Armenia. Curaçao uses the Netherlands Antilles figures.','Nearly even means the two largest groups are within 10 points of each other as shares of all Christians.']): tx(40,F+i*17,11.5,l,fill=MUT)
tx(1560,F+34,13,'Sources: Pew Research Center & UCDP',text_anchor='end',font_weight=600,fill=INK)
H2=int(F+58);o[0]=o[0].replace(f'0 {H}"',f'0 {H2}"').replace(f'height="{H}"',f'height="{H2}"');o[2]=o[2].replace(f'height="{H}"',f'height="{H2}"')
o.append('</svg>');open(OUT+'.svg','w').write('\n'.join(o));print(H2)
with open(OUT+'_data.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow('code,country,larger_denomination,nearly_even,catholic_pct_2010,protestant_pct_2010,orthodox_pct_2010,christian_pct_2020,battle_related_deaths_2016_2025,deaths_per_100k_per_year,conflict_class'.split(','))
  for r in sorted(rows,key=lambda r:(r['g'],-r['r'])): w.writerow([r['c'],r['n'],r['g'],'yes' if r['near'] else 'no',*r['s'],r['cs'],r['d'],round(r['r'],3),r['k']])
