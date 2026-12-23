import sys,csv,statistics as st;sys.path.insert(0,'.')
from eq2 import rows
from inflict import build,E,K
from who import N
from eq2 import kl
MODE=int(sys.argv[1]);rows,LL=build(MODE)
for r in rows:r['old']=r['es']['battle']+r['es']['civ'];r['tot']=r['t0'];r['q1']=kl(r['tot']);r['new']=r['nw']
OUT='out/'+('self-inflicted-deaths' if MODE==1 else 'deaths-inflicted-on-other-countries')+'-2016-2025';W=1600;INK='#15191E';MUT='#5A636D';BG='#F7F9FA'
CAT=[('High','over 1','#B8101C','#FFFFFF'),('Moderate','0.1 to 1','#EF7F56',INK),('Low','under 0.1','#F9D2BE',INK),('None','no deaths','#DDE3E8',INK)];CC={c[0]:c for c in CAT}
esc=lambda s:str(s).replace('&','&amp;').replace('<','&lt;')
TT=('Deaths Countries Cause at Home' if MODE==1 else 'Deaths Countries Inflict on Other Countries')+', by Political System and Religion';o=[]
def tx(x,y,s,t,**a): o.append(f'<text x="{x:g}" y="{y:g}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
def ln(y): o.append(f'<line x1="40" y1="{y}" x2="1560" y2="{y}" stroke="#CBD3DA"/>')
def bx(x,y,w,h,c,t=''): o.append(f'<rect x="{x:.2f}" y="{y:g}" width="{w:.2f}" height="{h}" fill="{c}">'+(f'<title>{esc(t)}</title>' if t else '')+'</rect>')
KS=('famine','custody','executed');XC={'famine':'#C98A00','custody':'#0B7F7A','executed':'#6A2BC0'};XN={'famine':'Man-made famine','custody':'Camps and prisons','executed':'Executions'}
XN['famine']='Man-made famine' if MODE==1 else 'Famine from blockade';HC=dict(XC);HC.update(battle='#15191E',civ='#C2188A');HC.update({'High':'#B8101C','Moderate':'#EF7F56','Low':'#F9D2BE'})
o.append('<defs>'+''.join(f'<pattern id="h{k}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="{c}"/><rect width="2.2" height="6" fill="#FFFFFF"/></pattern>' for k,c in HC.items())+'</defs>')
bx(40,0,56,7,'#E0000C');tx(40,50,32,TT,font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,79,18,'Civil wars, killings, man-made famine, camps and executions, 2016–2025. Every country counts equally, whatever its population.' if MODE==1 else 'Wars, air strikes, drone strikes and blockades abroad, 2016–2025. Every country counts equally, whatever its population.',fill=MUT)
BX,BW=230,440;DX,DW=705,215;PX,TX_,QX,CW=1010,1200,1390,110;D1,D2='#15191E','#C2188A';RP='#4A6FA5'
def head(x,a,b,c=''):tx(x,126,15.5,a,font_weight=700,fill=INK);tx(x,145,12,b,fill=MUT);tx(x,161,12,c,fill=MUT) if c else 0
head(BX,'Countries by death rate','Each bar is 100% of the group’s countries; each slice is one country')
head(DX,'Average death rate','Deaths per 100,000 people a year'+('' if MODE==1 else ' of the country'),'' if MODE==1 else 'that caused them')
if MODE==1:head(PX,'Political terror','1 (rule of law) to 5 (terror','on whole population)');head(TX_,'Torture by the state','0 (none) to 4 (systematic)');head(QX,'People displaced','Refugees and internally','displaced, % of population')
else:head(PX,'Countries involved','Share that killed people','abroad');head(TX_,'People killed abroad','Total deaths in ten years');head(QX,'Largest share','Country with the most, and','its part of the group’s rate')
x=BX
for n,l,c,_ in CAT:
  bx(x,170,12,12,c);tx(x+17,180,11.5,n,font_weight=600,fill=INK);tx(x+17+len(n)*7+4,180,11,l,fill=MUT);x+=17+len(n)*7+len(l)*5.7+16
x=DX
for c,t in((D1,'Battle deaths' if MODE==1 else 'Fighting and strikes'),(D2,'Killings of civilians')):bx(x,170,12,12,c);tx(x+17,180,11.5,t,fill=INK);x+=len(t)*6.1+32
x=DX
for k in (KS if MODE==1 else KS[:2]):bx(x,189,12,12,XC[k]);tx(x+16,199,11.5,XN[k],fill=INK);x+=len(XN[k])*6.1+26
bx(BX,189,30,12,'url(#hHigh)');tx(BX+37,199,11.5,'Diagonal lines: weaker source (estimated, not counted one by one)',fill=INK)
f=lambda q:'0' if q==0 else 'under 0.01' if q<.01 else f'{q:.2f}' if q<1 else f'{q:.1f}'
pc=lambda p:f'{p:.1f}%' if abs(p*2-round(p*2))<1e-9 and p!=int(p) else f'{p:.0f}%'
def m(v,k):
  z=[r[k] for r in v if r[k] is not None];return st.mean(z) if z else None
for r in rows:r['t']=None if r['tort'] is None else 4-r['tort']
G={};[G.setdefault(r['g'],[]).append(r) for r in rows];order=sorted(G,key=lambda g:-m(G[g],'tot'))
SC=3.4
def line(v,y,h,big):
  w=BW/len(v)
  for i,r in enumerate(sorted(v,key=lambda r:-r['tot'])):bx(BX+i*w,y,w-(.8 if len(v)>1 else 0),h,f"url(#h{r['q1']})" if r['wk'] and r['q1']!='None' else CC[r['q1']][2],f"{r['n']}: {r['tot']:.2f} deaths per 100,000 a year, {r['old']:.2f} of them conflict")
  if big:
    i=0
    for n,_,c,tc in CAT:
      k=sum(r['q1']==n for r in v)
      if k*w>=36:X=max(BX+22,BX+(i+k/2)*w);bx(X-21,y+h/2-10,42,20,c);tx(round(X,1),y+h/2+5,13.5,pc(k/len(v)*100),text_anchor='middle',font_weight=700,fill=tc)
      i+=k
  hh=18 if big else h;yy=y+(h-hh)/2;s=DW/13.2;z=dict(fill=INK,font_weight=700 if big else 400);fs=14 if big else 12;xx=DX
  seg=[]
  s=DW/(11.6 if MODE==1 else SC);AC=dict(XC,battle=D1,civ=D2);AN=dict(XN,battle='Fighting and strikes',civ='Killings of civilians')
  for k in K:
    for so in(1,0):seg.append((st.mean(r['es'][k] if so else r['ew'][k][1] for r in v),AC[k] if so else f'url(#h{k})',AN[k]+('' if so else ' (weaker source)')))
  for a,c,t in seg:
    a=min(a,(DX+DW-xx)/s) if MODE==2 else a
    if a*s>=.25:bx(xx,yy,a*s,hh,c,f'{t} {a:.3f}');xx+=a*s
  if MODE==2 and m(v,'tot')>SC:
    o.append(f'<path d="M{DX+DW-26} {yy+hh+3}l8 {-hh-6}h7l-8 {hh+6}z" fill="{BG}"/>')
  if xx==DX and m(v,'tot')>0:bx(DX,yy,1,hh,INK)
  tx(round(xx+8,1),y+h/2+5,fs,f(m(v,'tot')),**z)
  if MODE==2:
    t=sum(r['t0'] for r in v);nn=sum(r['t0']>0 for r in v)/len(v);q=round(sum(r['n0'] for r in v));top_=max(v,key=lambda r:r['t0'])
    bx(PX,yy,max(nn*CW,1),hh,RP);tx(round(PX+max(nn*CW,1)+7,1),y+h/2+5,fs,f'{nn*100:.0f}%',**z)
    bw=q/200000*CW;bx(TX_,yy,max(bw,1),hh,RP);tx(round(TX_+max(bw,1)+7,1),y+h/2+5,fs,f'{q:,}',**z)
    tx(QX,y+h/2+5,fs,f"{top_['n']} {100*top_['t0']/t:.0f}%" if t else 'None',**z);return
  for X_,k,lo,mx,u in((PX,'pts',1,5,''),(TX_,'t',0,4,''),(QX,'disp',0,11,'%')):
    q=m(v,k)
    if q is None:tx(X_,y+h/2+5,fs,'no score',fill=MUT);continue
    bw=(q-lo)/(mx-lo)*CW;bx(X_,yy,max(bw,1),hh,RP,f'{q:.3f}');n=sum(r[k] is not None for r in v)
    tx(round(X_+max(bw,1)+7,1),y+h/2+5,fs,(f'{q:.1f}' if not u else f(q)+u),**z)
SUB={'Christian':['Orthodox','Catholic','Protestant'],'Muslim':['Sunni','Shia']}
s=lambda g,k:sum(r['tot'] for r in sorted(G[g],key=lambda r:-r['tot'])[:k])/sum(r['tot'] for r in G[g])*100
top=lambda g,k:' and '.join(r['n'] for r in sorted(G[g],key=lambda r:-r['tot'])[:k])
rg=lambda v:f' Low to high estimates: {f(st.mean(r["new"][0] for r in v))} to {f(st.mean(r["new"][2] for r in v))}' if abs(st.mean(r["new"][0]-r["new"][2] for r in v))>.05 else ''
def note(v):
  t=sum(r['tot'] for r in v);w=[r for r in sorted(v,key=lambda r:-r['tot']) if r['tot']>0]
  if not w:return 'No deaths abroad on record' if MODE==2 else 'No deaths on record'
  if len(v)==1:return w[0]['n']+' is the only country, so this is not a pattern.'+rg(v)
  k=1 if w[0]['tot']/t>.85 or len(w)<2 else 2
  return ' and '.join(r['n'] for r in w[:k])+(' makes' if k==1 else ' make')+f" up {100*sum(r['tot'] for r in w[:k])/t:.0f}% of the average."+rg(v)
NOTE={g:note(G[g]) for g in G}
P={};[P.setdefault(r['i'],[]).append(r) for r in rows];po=sorted(P,key=lambda g:-m(P[g],'tot'))
PN={g:note(P[g]) for g in P}
PN['Monarchy']='Eswatini only. Other ruling monarchies, such as Saudi Arabia, are in the Muslim-majority group'
PL={'Other authoritarian':'Other authoritarian','Monarchy':'Ruling monarchy'}
def sec(y,t,d):
  ln(y);bx(40,y+1,1520,34,'#E9EEF2');tx(52,y+24,17,t,font_weight=700,fill=INK);tx(52+len(t)*9.3+14,y+24,13,d,fill=MUT);return y+35
def row(y,i,g,v,nm,note):
  ln(y);tx(40,y+31,14,i if m(v,'tot')>0 else '–',font_weight=700,fill=MUT);tx(60,y+29,16,nm,font_weight=700,fill=INK);tx(60,y+46,12,f'{len(v)} '+('country' if len(v)==1 else 'countries'),fill=MUT)
  line(v,y+13,32,True);tx(BX,y+62,12,note,fill=MUT);return y+74
y=sec(214,'By political system','Each country is in one group. Muslim-majority countries form their own group and are taken out of the others.')
for i,g in enumerate(po):
  y=row(y,i+1,g,P[g],PL.get(g,g),PN[g])
  if g=='Democracy':
    dg={};[dg.setdefault(r['dem'],[]).append(r) for r in P[g]]
    for q in sorted(dg,key=lambda q:-m(dg[q],'tot')):
      u=dg[q];tx(60,y+12,12,q,fill=INK);tx(BX-12,y+12,12,len(u),text_anchor='end',fill=MUT);line(u,y,15,False);y+=23
    y+=6
ln(y);tx(40,y+25,14,'–',font_weight=700,fill=MUT);tx(60,y+25,16,'Fascist',font_weight=700,fill=INK);tx(BX,y+25,13,'No country was under fascist rule in 2016–2025, so there is nothing to measure. This is not a score of zero.',fill=MUT);y+=40
y=sec(y+18,'By largest religion','The same countries sorted again, so do not add the two sections together.')
for i,g in enumerate(order):
  v=G[g];y=row(y,i+1,g,v,{'Other':'Other religions'}.get(g,g),NOTE[g])
  if g in SUB:
    for q in sorted(SUB[g],key=lambda q:-m([r for r in v if r['sub']==q],'tot')):
      u=[r for r in v if r['sub']==q];tx(76,y+12,13,q,fill=INK);tx(BX-14,y+12,12,len(u),text_anchor='end',fill=MUT);line(u,y,15,False);y+=23
    y+=6
ln(y);y+=32
exec(open('two_text.py').read())
for l in FOOT:
  w=l.split();cur=''
  for q in w:
    if len(cur)+len(q)>248:tx(40,y,11.5,cur,fill=MUT);y+=15.5;cur=''
    cur+=(' ' if cur else '')+q
  tx(40,y,11.5,cur,fill=MUT);y+=18
tx(1560,y+8,13,SRC,text_anchor='end',font_weight=600,fill=INK);H=int(y+30)
open(OUT+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter, Helvetica, Arial, sans-serif"><title>{TT}</title><rect width="{W}" height="{H}" fill="{BG}"/>'+'\n'.join(o)+'</svg>')
exec(open('two_csv.py').read())
print(H)
