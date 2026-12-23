import json
O='out/';d=json.load(open(O+'h2.json'));T,G,A,LH=d['T'],d['G'],d['A'],d['LH']
W=1600;INK='#15191E';MUT='#5A636D';BG='#F7F9FA'
HUE={'Christian':('#0B4FC4','#6FA3EA','#CFE0F7'),'Muslim':('#08702F','#5DBB74','#CDE9D0'),'Jewish':('#6A2BC0','#A47FE0','#DDD0F2'),'Buddhist':('#D95F00','#F3AC5A','#FBE3C4'),'Hindu':('#B8156F','#E87FB5','#F8D3E6'),'Unaffiliated':('#7A6240','#B8A585','#E3DACB'),'Other':('#0B7F7A','#5CC0BC','#C6ECEA')}
esc=lambda s:str(s).replace('&','&amp;').replace('<','&lt;')
o=['<defs>'+''.join(f'<pattern id="p{g}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="{c[2]}"/><rect width="3" height="7" fill="{c[0]}"/></pattern>' for g,c in HUE.items())+'</defs>']
def tx(x,y,s,t,**a): o.append(f'<text x="{x:g}" y="{y:g}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
def ln(y): o.append(f'<line x1="40" y1="{y}" x2="1560" y2="{y}" stroke="#CBD3DA"/>')
def box(x,y,w,h,c,t): o.append(f'<rect x="{x:.2f}" y="{y}" width="{max(w,.4):.2f}" height="{h}" fill="{c}"><title>{esc(t)}</title></rect>')
r=lambda v:f'{round(v,-2):,}' if v>=1000 else f'{v:,}'
TT='Conflict Deaths and Killings of Civilians by Largest Religion, 1989–2025'
o.append('<rect x="40" y="0" width="56" height="7" fill="#E0000C"/>')
tx(40,50,32,TT,font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,79,18,'Deaths where every named source is independent of the armies, governments and rebels involved',fill=MUT)
tx(40,102,14,'Starts in 1989, when event-by-event records that usually name their source begin. Older war totals mix official and unofficial counts, so they are left out.',fill=MUT)
nm=lambda g:'Other religions' if g=='Other' else g
order=sorted(T,key=lambda g:-T[g]['Tind'])
tx(40,146,20,'Total deaths, split by conflict',font_weight=700,fill=INK)
tx(40,167,13.5,'Solid segments are battle deaths, one per conflict. Striped segments are killings aimed at civilians, by country. Countries are grouped by their largest religion at the time; deaths count where they happened.',fill=MUT)
def bar(g,x0,bw,y,h,full,mxn,mxc,col):
  C=HUE[g];sc=bw/(T[g]['Tind'] if full else full_max);x=x0;L=[]
  for civ in(0,1):
    it=[(n[4:] if civ else n,v) for n,v in sorted(G[g].items(),key=lambda q:-q[1]) if v>0 and n.startswith('CIV ')==bool(civ)]
    nam=[q for q in it if not q[0].startswith('Other: ')][:mxc if civ else mxn];rest=[q for q in it if q not in nam]
    for i,(n,v) in enumerate(nam):
      w=v*sc;k='ABCDEFGH'[i] if civ else str(i+1);c=f'url(#p{g})' if civ else C[i%2];fc=INK if civ or i%2 else '#FFFFFF';d=False
      box(x,y,w-1.5 if w>4 else w,h,c,('Killings of civilians, ' if civ else '')+f'{n}: {v:,} deaths')
      nw=len(n)*7.5+14
      if h>=50 and w>nw+6:
        if civ:o.append(f'<rect x="{x+6:.1f}" y="{y+h/2-19}" width="{nw:.0f}" height="38" fill="{BG}"/>')
        tx(round(x+12,1),y+h/2-3,13.5,n,font_weight=700,fill=fc);tx(round(x+12,1),y+h/2+14,13,r(v),fill=fc);d=True
      elif h<50 and w>nw+50:
        if civ:o.append(f'<rect x="{x+6:.1f}" y="{y+h/2-11}" width="{nw+44:.0f}" height="22" fill="{BG}"/>')
        o.append(f'<text x="{x+12:.1f}" y="{y+h/2+5}" font-size="13.5" font-weight="700" fill="{fc}">{esc(n)} <tspan font-weight="400">{r(v)}</tspan></text>');d=True
      elif w>=13:
        if civ:o.append(f'<rect x="{x+(w-1.5)/2-6.5:.1f}" y="{y+h/2-9}" width="13" height="18" fill="{BG}"/>')
        tx(round(x+(w-1.5)/2,1),y+h/2+5,12 if w>17 else 10.5,k,text_anchor='middle',font_weight=700,fill=fc)
      if not d:L.append((k,('Killings: ' if civ and full else '')+n,v))
      x+=w
    q=sum(v for _,v in rest)
    if q:
      box(x,y,q*sc-(1.5 if q*sc>4 else 0),h,C[2],f'Other {"killings of civilians" if civ else "conflicts"}: {q:,} deaths');x+=q*sc
      L.append(('','Other killings of civilians' if civ else 'Other conflicts',q))
    if civ==0 and not full:L.append(None)
  cw=(1560-x0)/col;i=0;Y0=y+h+21;mxr=-1
  for e in L:
    if e is None:
      i=(i+col-1)//col*col;tx(x0,Y0+(i//col)*19,12.5,'Killings aimed at civilians (striped):',font_weight=700,fill=INK);i+=1;continue
    k,n,v=e;X=x0+(i%col)*cw;Y=Y0+(i//col)*19
    if k:tx(X,Y,12.5,k,font_weight=700,fill=C[0])
    else:box(X,Y-9,9,9,C[2],'')
    o.append(f'<text x="{X+(20 if len(k)>1 else 15):.1f}" y="{Y}" font-size="12.5" fill="{INK}">{esc(n)} <tspan fill="{MUT}">{r(v)}</tspan></text>');mxr=i//col;i+=1
  return y+h+(21+mxr*19 if L else 0)
full_max=T[order[0]]['Tind'];y=190
def lab(g,y,h):
  t=T[g];tx(40,y+20,17,nm(g),font_weight=700,fill=INK);tx(40,y+40,15,r(t['Tind']),font_weight=600,fill=INK);tx(40,y+57,12.5,'deaths',fill=MUT)
for g in order[:2]:
  lab(g,y,58);y=bar(g,190,1370,y,58,False,12,5,4)+34
ln(y-12);y+=16
tx(40,y,20,'The five smaller totals, each stretched to full width',font_weight=700,fill=INK)
sm=sum(T[g]['Tind'] for g in order[2:])
tx(40,y+21,13.5,f'Together they are {sm:,} deaths, about {sm/full_max*100:.0f}% of the longest bar above, so bar length cannot be compared between rows here. With so few deaths, treat the splits as rough.',fill=MUT);y+=42
for g in order[2:]:
  tx(40,y+17,16,nm(g),font_weight=700,fill=INK);tx(40,y+35,13,f'{r(T[g]["Tind"])} deaths',fill=MUT);y=bar(g,190,1370,y,36,True,5,3,4)+24
ln(y-8);y+=22
tx(40,y,20,'Does the order hold up?',font_weight=700,fill=INK)
tx(40,y+21,13.5,'Deaths per 100,000 people a year, counted three ways, and the share of all recorded deaths that passed the source test',fill=MUT);y+=50
R=[('Independent sources, 1989–2025','Tind','py'),('Independent sources, 2012–2025','Ti12','py12'),('All UCDP records, 1989–2025','Tall','py')]
XS=[190,560,930];f=lambda q:'–' if q is None else '0' if q==0 else 'under 0.01' if q<.01 else f'{q:.2f}'
for (n,_,_),X in zip(R,XS):tx(X,y,13.5,n,font_weight=700,fill=INK)
tx(1310,y,13.5,'Passed the source test',font_weight=700,fill=INK);y+=12
for g in order:
  t=T[g];tx(40,y+15,14,nm(g),font_weight=600,fill=INK)
  for (n,a,b),X in zip(R,XS):
    q=1e5*t.get(a,0)/t[b] if t.get(b) else None;w=(q or 0)/3.1*270
    if q:box(X,y+2,max(w,1.5),17,HUE[g][0],f'{nm(g)}: {q:.3f}')
    tx(round(X+max(w,1.5 if q else 0)+(8 if q else 0),1),y+15,13,f(q),fill=INK)
  p=t['Tind']/t['Tall']*100;tx(1310,y+15,13,f'{p:.0f}% of {r(t["Tall"])}',fill=INK);y+=27
ln(y+8);y+=30
RW='CIV Rwandan genocide (1994)';lh=LH[RW];M=T['Muslim'];C=T['Christian']
N=[f'Rwanda 1994: only {r(G["Christian"][RW])} of the {r(lh[1])} deaths UCDP records pass, because most local counts come from the Rwandan government’s own memorial commission. UCDP’s range is {r(lh[0])} to {r(lh[2])}. Human Rights Watch puts the toll at 500,000 or more.',
f'What changed: on battle deaths alone the Muslim-majority total was larger ({r(M["independent"])} to {r(C["independent"])}). With killings of civilians the Christian-majority total is larger ({r(C["Tind"])} to {r(M["Tind"])}), mainly because of Rwanda. Per person, Muslim-majority countries stay first in all three counts.',
'Killings aimed at civilians are UCDP’s “one-sided violence”: deliberate killings by a government or organized group with at least 25 victims in a year. Killings of prisoners inside state facilities are excluded by UCDP, and no source covers them for every country, so they are not in these totals.',
'Set aside: any record that cites an army, government or rebel group, or names no source. Source names were sorted by keyword rules, so a few may be misfiled. Ranges for every conflict are in the data file. This does not show that religion caused a conflict.',
'Deaths count where they happened. Bosnia counts as Christian-majority during its war (Orthodox and Catholic together, 51% to 40% in 1995). Russia counts as unaffiliated until 1997. “Other” is mainly traditional religions. Most of the Syria count comes from one monitor, the Syrian Observatory for Human Rights.',
'Starts in 1989, the first year UCDP records exist. Religion: Correlates of War World Religion Project (1989–2009), Pew Research Center (from 2010). Deaths: UCDP Georeferenced Event Dataset 26.1. Population: World Bank.']
for s in N:
  w=s.split();l=''
  for q in w:
    if len(l)+len(q)>250:tx(40,y,11.5,l,fill=MUT);y+=15.5;l=''
    l+=(' ' if l else '')+q
  tx(40,y,11.5,l,fill=MUT);y+=18
tx(1560,y+6,13,'Sources: UCDP, Correlates of War & Pew Research Center',text_anchor='end',font_weight=600,fill=INK);H=int(y+28)
s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter, Helvetica, Arial, sans-serif"><title>{TT}</title><rect width="{W}" height="{H}" fill="{BG}"/>'+'\n'.join(o)+'</svg>'
open(O+'conflict-deaths-by-religion-1989-2025-v2.svg','w').write(s);print(H)
