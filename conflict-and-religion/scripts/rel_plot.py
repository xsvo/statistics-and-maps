import sys,io,contextlib,math,csv,statistics as st
sys.path.insert(0,'.');OUT=sys.argv[1]
sys.argv=['x','t']
with contextlib.redirect_stdout(io.StringIO()): import map as M
from rel_data import rows
R={r['c']:r for r in rows}
W,H=1800,1130;INK='#15191E';MUT='#5A636D';BG='#F7F9FA'
COL={'Christian':('#CFE0F7','#6FA3EA','#0B4FC4'),'Muslim':('#CDE9D0','#5DBB74','#08702F'),'Jewish':('#DDD0F2','#A47FE0','#6A2BC0'),'Buddhist':('#FBE3C4','#F3AC5A','#D95F00'),'Hindu':('#F8D3E6','#E87FB5','#B8156F'),'Unaffiliated':('#E3DACB','#B8A585','#7A6240'),'Other':('#C6ECEA','#5CC0BC','#0B7F7A')}
LV=['Low','Moderate','High']
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;')
T='World Religions and Armed Conflict, Compared by Country'
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter, \'Helvetica Neue\', Helvetica, Arial, sans-serif">',f'<title>{T}</title>',f'<rect width="{W}" height="{H}" fill="{BG}"/>','<rect x="40" y="0" width="56" height="7" fill="#E0000C"/>']
def tx(x,y,s,t,**a): o.append(f'<text x="{x:g}" y="{y:g}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
def ln(x1,y1,x2,y2,c,w=1): o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"/>')
def rect(x,y,w,h,f,s='none'): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" fill="{f}" stroke="{s}"/>')
tx(40,50,32,T,font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,79,18,'Each country is counted under its largest religious group, recent decade',fill=MUT)
# left panel
tx(40,126,20,'Ranked by battle deaths per person',font_weight=700,fill=INK)
tx(40,148,13.5,'Yearly battle-related deaths per 100,000 people, all countries in the group together',fill=MUT)
def S(v):
  D=sum(r['dl'] for r in v);t=sorted(v,key=lambda r:-r['dl'])
  return dict(n=len(v),rate=D/sum(r['pop'] for r in v)*1e4,med=st.median(r['rx'] for r in v),hi=sum(r['k']=='High' for r in v),D=D,t=t,sh=lambda k:sum(r['dl'] for r in t[:k])/D*100)
f=lambda q:'0' if q==0 else 'under 0.001' if q<.001 else f'{q:.2f}' if q<1 else f'{q:.1f}'
CN,CM,CH=590,665,740;BX=200;BW=290;mx=18.6
y=186
for x,a,b in((CN,'Countries','in group'),(CM,'Median','country'),(CH,'High','over 1')): tx(x,y-10,12.5,a,text_anchor='middle',font_weight=600,fill=INK);tx(x,y+5,11.5,b,text_anchor='middle',fill=MUT)
y+=18
G={g:[r for r in rows if r['g']==g] for g in COL}
order=sorted(G,key=lambda g:-S(G[g])['rate'])
SUB={'Christian':['Orthodox','Catholic','Protestant'],'Muslim':['Sunni','Shia']}
NOTE={'Christian':'Ukraine and Ethiopia: {:.0f}% of these deaths'.format(S(G['Christian'])['sh'](2)),'Muslim':'Afghanistan and Syria: {:.0f}%; Palestine: {:.0f}%'.format(S(G['Muslim'])['sh'](2),62626/S(G['Muslim'])['D']*100),
'Jewish':'One country: Israel','Buddhist':'Myanmar: {:.0f}% of these deaths'.format(S(G['Buddhist'])['sh'](1)),'Hindu':'Three countries: India, Nepal, Mauritius','Unaffiliated':'China, Japan, Vietnam, Netherlands and others','Other':'One country: Taiwan (folk religions, Taoism)'}
NM={'Other':'Other religions'}
print([(r['n'],r['d']) for r in S(G['Muslim'])['t'][:4]],order)
for i,g in enumerate(order):
  s=S(G[g]);ln(40,y,780,y,'#CBD3DA')
  tie=i and s['rate']<.001
  tx(40,y+29,15,'–' if s['rate']==0 else str(i+1),font_weight=700,fill=MUT)
  tx(64,y+29,15.5,NM.get(g,g),font_weight=700,fill=INK)
  rect(BX,y+15,max(1.5,s['rate']/mx*BW),20,COL[g][2]);tx(BX+max(1.5,s['rate']/mx*BW)+8,y+30,13.5,f(s['rate']),font_weight=700,fill=INK)
  for x,t in((CN,s['n']),(CM,f(s['med'])),(CH,s['hi'])): tx(x,y+30,14,str(t),text_anchor='middle',font_weight=600,fill=INK)
  tx(64,y+48,12,NOTE[g],fill=MUT);y+=62
  if g in SUB:
    for q in sorted(SUB[g],key=lambda q:-S([r for r in G[g] if r['sub']==q])['rate']):
      s=S([r for r in G[g] if r['sub']==q]);tx(82,y+9,13,q,fill=INK)
      w=max(1.5,s['rate']/mx*BW);rect(BX,y-2,w,13,COL[g][1]);tx(BX+w+8,y+9,12.5,f(s['rate']),fill=INK)
      for x,t in((CN,s['n']),(CM,f(s['med'])),(CH,s['hi'])): tx(x,y+9,12.5,str(t),text_anchor='middle',fill=MUT)
      y+=23
    y+=4
ln(40,y,780,y,'#CBD3DA')
tx(40,y+19,11.5,'Not in a sub-row: Lebanon and Oman (no clear Sunni or Shia majority), Côte d’Ivoire, France, the UK and Australia (no majority religion).',fill=MUT)
Lend=y+30
# right map
MX0,MX1=820,1760;MW=MX1-MX0;MT=170;MH=452
tx(MX0,126,20,'Where conflict is highest',font_weight=700,fill=INK)
tx(MX0,148,13.5,'Color shows the largest religious group. Stronger color means more battle deaths per person.',fill=MUT)
rect(MX0,MT,MW,MH,'#DFE6EB')
M.X0=(MX0+MX1)/2;M.sc=(MW-16)/(2*M.xm);M.Y0=MT+10
o.append('<g stroke="#FFFFFF" stroke-width="0.5" stroke-linejoin="round" fill-rule="evenodd">')
for c in sorted(M.G):
  d=M.path(M.unary_union(M.G[c]))
  if not d: continue
  if c in R: r=R[c];fl=COL[r['g']][LV.index(r['k'])];t=f"{r['n']}: largest group {r['g']} ({r['top']:.0f}%), {r['rx']:.2f} battle-related deaths per 100,000 a year"
  else: fl='#AEB7BF';t=c[1:]+': no data'
  o.append(f'<path fill="{fl}" d="{d}"><title>{esc(t)}</title></path>')
o.append('</g>')
halo=dict(paint_order='stroke',stroke='#FFFFFF',stroke_width=3.5,stroke_linejoin='round')
def P_(lo,la): x,yy=M.rob.transform(lo,la);return M.X0+x*M.sc,M.Y0+(M.ytop-yy)*M.sc
for n,lo,la,dx,dy,an in(('Ukraine',31,49,-34,-26,'end'),('Palestine',34.4,31.4,-62,-6,'end'),('Syria',38.5,35,-52,-30,'end'),('Afghanistan',66,34,60,-34,'start'),('Ethiopia',40,8,62,22,'start'),('Somalia',46,5,42,30,'start'),('Yemen',47.5,15.5,42,14,'start'),('Mexico',-102,23.5,-40,18,'end'),('Myanmar',96,21,-14,88,'middle')):
  a,b=P_(lo,la);ln(a,b,a+dx,b+dy,INK,0.9);o.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="2" fill="{INK}"/>')
  tx(round(a+dx+(4 if an=='start' else -4 if an=='end' else 0),1),round(b+dy+(4 if an!='middle' else 13),1),12,f"{n} {[r['rx'] for r in rows if r['n']==n][0]:.0f}",text_anchor=an,font_weight=600,fill=INK,**halo)
# legend
LY=MT+MH+30
tx(MX0,LY,13,'Largest religious group and battle deaths per 100,000 a year',font_weight=600,fill=INK)
for j,(a,b) in enumerate((('Low','under 0.1'),('Moderate','0.1 to 1'),('High','over 1'))): tx(MX0,LY+46+j*21,12,a,font_weight=600,fill=INK);tx(MX0+70,LY+46+j*21,11.5,b,fill=MUT)
have={(r['g'],r['k']) for r in rows}
for i,g in enumerate(order):
  x=MX0+140+i*98
  tx(x+44,LY+24,12,{'Other':'Other'}.get(g,g),text_anchor='middle',fill=INK)
  for j,k in enumerate(LV):
    if (g,k) in have: rect(x,LY+33+j*21,88,18,COL[g][j])
    else: tx(x+44,LY+46+j*21,12,'none',text_anchor='middle',fill='#87919A')
rect(MX0+834,LY-10,12,12,'#AEB7BF');tx(MX0+852,LY,11.5,'No data',fill=MUT)
# findings
y=LY+136;ln(MX0,y-22,MX1,y-22,'#CBD3DA')
tx(MX0,y+6,20,'What the data shows',font_weight=700,fill=INK);y+=34
c,m=S(G['Christian']),S(G['Muslim'])
A=['The order depends on the measure. Per person, the Christian',f'({c["rate"]:.1f}) and Muslim ({m["rate"]:.1f}) groups are nearly level.','','By country, high conflict is more common in the Muslim group:',f'{m["hi"]} of {m["n"]} countries ({m["hi"]/m["n"]*100:.0f}%), against {c["hi"]} of {c["n"]} ({c["hi"]/c["n"]*100:.0f}%) in the','Christian group.']
B=['A few wars set most of these totals, so one war starting or','ending can change the ranking. Groups with only one to three','countries say little about a religion.','','Deaths are counted where they happened. They do not show who','did the killing, or that religion was the reason.']
for k,(ls,x) in enumerate(((A,MX0),(B,MX0+482))):
  yy=y
  for l in ls:
    if l: tx(x,yy,13.5,l,fill=INK);yy+=19
    else: yy+=9
  y2=yy
F=max(Lend,y2)+30
for i,l in enumerate(['200 countries and territories. Religion: Pew’s 2020 estimates; a country’s largest group may be under half its people. Sunni, Shia, Catholic, Protestant and Orthodox: Pew’s 2009 and 2010 estimates.','Conflict: battle-related deaths, 2016–2025, state-based and non-state; attacks on civilians alone are not counted. UCDP records Gaza and the West Bank under Israel; here those deaths are placed with Palestine and counted once.']): tx(40,F+i*17,11.5,l,fill=MUT)
tx(1760,F+17,13,'Sources: Pew Research Center & UCDP',text_anchor='end',font_weight=600,fill=INK)
h=int(F+42)
o[0]=o[0].replace(f'{W} {H}"',f'{W} {h}"').replace(f'height="{H}"',f'height="{h}"');o[2]=o[2].replace(f'height="{H}"',f'height="{h}"')
o.append('</svg>');open(OUT+'.svg','w').write('\n'.join(o));print(h)
with open(OUT+'_data.csv','w',newline='') as fo:
  w=csv.writer(fo);w.writerow('code,country,largest_religious_group,largest_group_share_pct,denomination,battle_related_deaths_2016_2025,population_2020,deaths_per_100k_per_year,conflict_class'.split(','))
  for r in sorted(rows,key=lambda r:-r['rx']): w.writerow([r['c'],r['n'],r['g'],r['top'],r['sub'] or '',r['dl'],r['pop'],round(r['rx'],4),r['k']])
