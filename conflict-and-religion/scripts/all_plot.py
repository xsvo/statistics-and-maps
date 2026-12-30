import sys,csv,statistics as st;sys.path.insert(0,'.')
from eq2 import rows
from extra import full,KS,X,more;from eq2 import kl
rows=full()
for r in rows:r['old']=r['tot'];r['tot']=r['new'][1];r['q1']=kl(r['tot']);r['wk']=r['weak'][1]>r['tot']/2
OUT='out/political-systems-religions-all-deaths';W=1600;INK='#15191E';MUT='#5A636D';BG='#F7F9FA'
CAT=[('High','over 1','#B8101C','#FFFFFF'),('Moderate','0.1 to 1','#EF7F56',INK),('Low','under 0.1','#F9D2BE',INK),('None','no deaths','#DDE3E8',INK)];CC={c[0]:c for c in CAT}
esc=lambda s:str(s).replace('&','&amp;').replace('<','&lt;')
TT='Conflict, Famine, Camps and Executions by Political System and Religion';o=[]
def tx(x,y,s,t,**a): o.append(f'<text x="{x:g}" y="{y:g}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
def ln(y): o.append(f'<line x1="40" y1="{y}" x2="1560" y2="{y}" stroke="#CBD3DA"/>')
def bx(x,y,w,h,c,t=''): o.append(f'<rect x="{x:.2f}" y="{y:g}" width="{w:.2f}" height="{h}" fill="{c}">'+(f'<title>{esc(t)}</title>' if t else '')+'</rect>')
XC={'famine':'#C98A00','custody':'#0B7F7A','executed':'#6A2BC0'};XN={'famine':'Man-made famine','custody':'Camps and prisons','executed':'Executions'}
HC=dict(XC);HC.update({'High':'#B8101C','Moderate':'#EF7F56','Low':'#F9D2BE'})
o.append('<defs>'+''.join(f'<pattern id="h{k}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="{c}"/><rect width="2.2" height="6" fill="#FFFFFF"/></pattern>' for k,c in HC.items())+'</defs>')
bx(40,0,56,7,'#E0000C');tx(40,50,32,TT,font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,79,18,'The same 200 countries and territories sorted twice, 2016–2025. Every country counts equally, whatever its population.',fill=MUT)
BX,BW=230,440;DX,DW=705,215;PX,TX_,QX,CW=1010,1200,1390,110;D1,D2='#15191E','#C2188A';RP='#4A6FA5'
def head(x,a,b,c=''):tx(x,126,15.5,a,font_weight=700,fill=INK);tx(x,145,12,b,fill=MUT);tx(x,161,12,c,fill=MUT) if c else 0
head(BX,'Countries by death rate','Each bar is 100% of the group’s countries; each slice is one country')
head(DX,'Average death rate','Deaths per 100,000 people a year')
head(PX,'Political terror','1 (rule of law) to 5 (terror','on whole population)');head(TX_,'Torture by the state','0 (none) to 4 (systematic)');head(QX,'People displaced','Refugees and internally','displaced, % of population')
x=BX
for n,l,c,_ in CAT:
  bx(x,170,12,12,c);tx(x+17,180,11.5,n,font_weight=600,fill=INK);tx(x+17+len(n)*7+4,180,11,l,fill=MUT);x+=17+len(n)*7+len(l)*5.7+16
x=DX
for c,t in((D1,'Battle deaths'),(D2,'Killings of civilians')):bx(x,170,12,12,c);tx(x+17,180,11.5,t,fill=INK);x+=len(t)*6.1+32
x=DX
for k in KS:bx(x,189,12,12,XC[k]);tx(x+16,199,11.5,XN[k],fill=INK);x+=len(XN[k])*6.1+26
bx(BX,189,30,12,'url(#hHigh)');tx(BX+37,199,11.5,'Diagonal lines: weaker source (estimated, not counted one by one)',fill=INK)
f=lambda q:'0' if q==0 else 'under 0.01' if q<.01 else f'{q:.2f}' if q<1 else f'{q:.1f}'
pc=lambda p:f'{p:.1f}%' if abs(p*2-round(p*2))<1e-9 and p!=int(p) else f'{p:.0f}%'
def m(v,k):
  z=[r[k] for r in v if r[k] is not None];return st.mean(z) if z else None
for r in rows:r['t']=None if r['tort'] is None else 4-r['tort']
G={};[G.setdefault(r['g'],[]).append(r) for r in rows];order=sorted(G,key=lambda g:-m(G[g],'tot'))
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
  seg=[(m(v,'rx'),D1,'battle deaths'),(m(v,'cx'),D2,'killings of civilians')]
  for k in KS:
    for so in(1,0):seg.append((st.mean(r['er'][k,so][1] for r in v),XC[k] if so else f'url(#h{k})',XN[k]+('' if so else ' (weaker source)')))
  for a,c,t in seg:
    if a*s>=.25:bx(xx,yy,a*s,hh,c,f'{t} {a:.3f}');xx+=a*s
  if xx==DX and m(v,'tot')>0:bx(DX,yy,1,hh,INK)
  tx(round(xx+8,1),y+h/2+5,fs,f(m(v,'tot')),**z)
  for X_,k,lo,mx,u in((PX,'pts',1,5,''),(TX_,'t',0,4,''),(QX,'disp',0,11,'%')):
    q=m(v,k)
    if q is None:tx(X_,y+h/2+5,fs,'no score',fill=MUT);continue
    bw=(q-lo)/(mx-lo)*CW;bx(X_,yy,max(bw,1),hh,RP,f'{q:.3f}');n=sum(r[k] is not None for r in v)
    tx(round(X_+max(bw,1)+7,1),y+h/2+5,fs,(f'{q:.1f}' if not u else f(q)+u),**z)
SUB={'Christian':['Orthodox','Catholic','Protestant'],'Muslim':['Sunni','Shia']}
s=lambda g,k:sum(r['tot'] for r in sorted(G[g],key=lambda r:-r['tot'])[:k])/sum(r['tot'] for r in G[g])*100
top=lambda g,k:' and '.join(r['n'] for r in sorted(G[g],key=lambda r:-r['tot'])[:k])
NOTE={g:f'{top(g,2)} make up {s(g,2):.0f}% of the average death rate' for g in('Muslim','Christian')};rg=lambda v:f' Low to high estimates: {st.mean(r["new"][0] for r in v):.1f} to {st.mean(r["new"][2] for r in v):.1f}'
for g in('Muslim','Christian'):NOTE[g]+='.'+rg(G[g])
NOTE.update({'Buddhist':f'Myanmar makes up {s("Buddhist",1):.0f}% of the average death rate','Jewish':'Israel is the only country, so this is not a pattern. Gaza’s deaths count under Palestine, where they happened','Hindu':'India, Nepal and Mauritius only','Unaffiliated':f'North Korea makes up {s("Unaffiliated",1):.0f}% of the average, mostly an estimate for its prison camps.'+rg(G['Unaffiliated']),'Other':'Taiwan only (folk religions, Taoism)'})
P={};[P.setdefault(r['i'],[]).append(r) for r in rows];po=sorted(P,key=lambda g:-m(P[g],'tot'))
sp=lambda g,k:sum(r['tot'] for r in sorted(P[g],key=lambda r:-r['tot'])[:k])/sum(r['tot'] for r in P[g])*100
tp=lambda g,k:' and '.join(r['n'] for r in sorted(P[g],key=lambda r:-r['tot'])[:k])
ukr=[r for r in rows if r['c']=='UKR'][0]
PN={'Muslim-majority':f'{tp("Muslim-majority",2)} make up {sp("Muslim-majority",2):.0f}% of the average. Same countries as the Muslim row below.'+rg(P['Muslim-majority']),'Other authoritarian':f'{tp("Other authoritarian",2)} make up {sp("Other authoritarian",2):.0f}% of the average.'+rg(P['Other authoritarian']),'Monarchy':'Eswatini only. Other ruling monarchies are Muslim-majority, such as Saudi Arabia, or not rated as one','Democracy':f'{tp("Democracy",2)} make up {sp("Democracy",2):.0f}% of the average','Communist':f'North Korea makes up {sp("Communist",1):.0f}% of the average, mostly an estimate for its prison camps.'+rg(P['Communist'])}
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
tx(40,y,20,'What it shows',font_weight=700,fill=INK);tx(700,y,20,'The largest numbers added',font_weight=700,fill=INK);y+=25
mm=lambda g:m(P[g],'tot');oa,mu_=P['Other authoritarian'],P['Muslim-majority'];car=[r for r in rows if r['c']=='CAF'][0]
nc=(mm('Other authoritarian')*len(oa)-car['er']['famine',0][1])/len(oa)
A=[f'Adding these deaths moves other authoritarian countries to first ({m(oa,"old"):.1f} becomes {mm("Other authoritarian"):.1f}),',f'ahead of Muslim-majority countries ({m(mu_,"old"):.1f} becomes {mm("Muslim-majority"):.1f}).',
f'That order is not certain. It rests on one estimate, for the Central African Republic,','where the source gives “100,000+” as no full count exists. Most were from disease. If not',f'counted as man-made famine, other authoritarian is {nc:.1f} and Muslim-majority is first.',
f'Communist countries rise from under 0.01 to {mm("Communist"):.1f}, almost all from North Korea.',
f'Democracies stay at {mm("Democracy"):.2f}. The killings in Venezuela and the Philippines count under','other authoritarian, and US executions are too few to change the average.',
'Counting only strong sources, Muslim-majority stays first (%.1f to %.1f).'%(m(mu_,'solid'),m(oa,'solid'))]
for i,l in enumerate(A):tx(40,y+i*19,13,l,fill=INK)
nm={r['c']:r['n'] for r in rows};L=sorted([q for q in X if q[3]>=2500],key=lambda q:-q[3])
SR={'famine':'Conflict-famine study (de Waal)'}
src={('SSD','famine'):'London School of Hygiene study',('SDN','famine'):'UK estimate, carried forward',('PSE','famine'):'Household survey, extended',('PRK','custody'):'UN prisoner count, guard testimony',('SYR','custody'):'Syrian Network for Human Rights',('NGA','custody'):'Amnesty, half of ten-year total',('CHN','executed'):'Dui Hua, carried forward',('PHL','executed'):'UN human rights office',('VEN','executed'):'UN human rights office',('IRN','executed'):'Amnesty, confirmed cases'}
SH={'War famine 2016-21':'War famine, 2016–21','Tigray 2021-22 (disputed by Ethiopia)':'Tigray famine, 2021–22 (disputed)','Northeast Nigeria war 2016-19':'War famine in the northeast, 2016–19','War and state collapse 2020-23, mostly disease':'War and state collapse, 2020–23','War and siege, 8 of the 12 years 2012-23':'War and siege hunger','Gaza, hunger and disease to Aug 2025':'Gaza, hunger and disease to Aug 2025','Famine 2024-25':'Famine, 2024–25','Killings in security operations 2018 to May 2019':'Security killings, 2018 to May 2019','Drug war killings from July 2016':'Drug war killings','Death penalty (state secret)':'Death penalty (state secret)'}
for i,q in enumerate(L):
  yy=y+i*19;bx(700,yy-10,12,12,XC[q[1]] if q[5] else f'url(#h{q[1]})');tx(719,yy,13,nm[q[0]],font_weight=700,fill=INK);tx(908,yy,13,SH.get(q[6],q[6]),fill=INK)
  tx(1330,yy,13,f'{q[3]:,}'+(f' ({q[2]:,}–{q[4]:,})' if q[2]!=q[4] else ''),text_anchor='end',fill=INK);tx(1345,yy,12,src.get((q[0],q[1]),SR.get(q[1],'')),fill=MUT)
y+=max(len(L),len(A))*19+16
for l in ['What was added: man-made famine means hunger and related disease that specialist studies or governments link to war, blockade or state policy; it is not proof of intent in each case. Camps and prisons covers deaths under torture, hunger or neglect in detention. Executions covers the death penalty and killings by security forces reported by the UN or rights groups. No country-level count of forced-labor deaths exists outside North Korea’s camps.',
'Weaker sources, with diagonal lines: UN and academic models, rights-group estimates, testimony, and totals divided evenly by year or carried forward for this chart. North Korea’s camp figure is 80,000–120,000 prisoners multiplied by a former guard’s report of 3–4% dying each year. The Central African and Syrian famine figures come from a study that writes “100,000+” where data are lacking. Strong sources count case by case: UCDP, Amnesty’s confirmed executions and documented prison deaths. A country with no added deaths may just have no records.',
'Left out: Somalia’s 71,000 excess deaths in 2022–24, because the study names drought as the main cause; including them would raise Muslim-majority by about 0.8. Death classes use the new totals. Some famine totals include disease and lack of health care.',
'Political system: V-Dem yearly ratings; each country gets the type it had in most of the ten years, or the most recent type in a tie (19 changed type). Communist states are listed by hand. Territories take the type of the country that governs them. Nine small states that V-Dem does not rate, such as the Bahamas and Samoa, are classed as democracies, following Freedom House. Types of democracy follow Wikipedia’s lists of government systems, with a few placed by hand; “constitutional monarchy” means a parliamentary democracy with a king or queen. Switzerland and Micronesia, whose governments are chosen by parliament, count as parliamentary republics. India counts as authoritarian because V-Dem has rated it an electoral autocracy since 2017.',
'Deaths: UCDP Georeferenced Event Dataset 26.1, best estimates, counted where they happened. Killings of civilians are deliberate killings by a government or organized group with at least 25 victims a year; UCDP leaves out killings inside prisons and other state facilities.',
'Political terror: Political Terror Scale 2026, average of Amnesty, Human Rights Watch and US State Department scores; it covers political imprisonment, torture and killings (187 of 200 countries). It scores Israel’s conduct in the occupied territories separately (level 5 in 2023–2025), and that is not in the Israel or Palestine scores. Torture: V-Dem expert ratings, reversed so higher is worse (176 of 200; West Bank only for Palestine).',
'Displacement: UNHCR and IDMC, ten-year average by country of origin, not counting the 6 million Palestine refugees registered with UNRWA. No arrest count covers every country; political imprisonment is part of the terror score. Religion: Pew 2020; denominations: Pew 2009 and 2010.',
'This shows conflict and repression by political system and largest religion. It does not show that either one caused them, or who was responsible.']:
  w=l.split();cur=''
  for q in w:
    if len(cur)+len(q)>248:tx(40,y,11.5,cur,fill=MUT);y+=15.5;cur=''
    cur+=(' ' if cur else '')+q
  tx(40,y,11.5,cur,fill=MUT);y+=18
tx(1560,y+8,13,'Sources: UCDP, Amnesty International, World Peace Foundation, UN, V-Dem, Political Terror Scale, UNHCR, IDMC & Pew',text_anchor='end',font_weight=600,fill=INK);H=int(y+30)
open(OUT+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter, Helvetica, Arial, sans-serif"><title>{TT}</title><rect width="{W}" height="{H}" fill="{BG}"/>'+'\n'.join(o)+'</svg>')
from eq2 import lo,hi
wr=csv.writer(open('out/political-systems-religions-all-deaths-data.csv','w',newline=''));wr.writerow('country,code,political_system,type_of_democracy,years_if_type_changed,how_classed,largest_religion,denomination,population_2020,battle_deaths_2016_2025,civilians_killed_best,civilians_killed_low,civilians_killed_high,famine_best,camps_prisons_best,executions_best,share_from_weaker_sources,total_rate_low,total_rate_high,conflict_only_rate,battle_rate_per_100k_year,civilian_rate_per_100k_year,total_rate,class_battle_only,class_with_civilians,political_terror_1_to_5,torture_0_to_4_higher_is_worse,displaced_pct_of_population'.split(','))
R=lambda q,n:'' if q is None else round(q,n)
for r in sorted(rows,key=lambda r:-r['tot']):wr.writerow([r['n'],r['c'],r['i'],r['dem'],r['by'],r['how'],r['g'],r['sub'] or '',round(r['p2']),r['dl'],r['civ'],lo.get(r['c'],0),hi.get(r['c'],0),*[r['e'][k,0][1]+r['e'][k,1][1] for k in KS],R(r['weak'][1]/r['tot'],3) if r['tot'] else '',R(r['new'][0],4),R(r['new'][2],4),R(r['old'],4),R(r['rx'],4),R(r['cx'],4),R(r['tot'],4),r['q0'],r['q1'],R(r['pts'],2),R(r['t'],2),R(r['disp'],3)])
for g in order:print(g,[round(m(G[g],k),2) if m(G[g],k) is not None else None for k in('tot','pts','t','disp')])
for g in SUB:
  for q in SUB[g]:u=[r for r in G[g] if r['sub']==q];print(q,[round(m(u,k),2) for k in('rx','tot','pts','t','disp')])
print(sum(r['civ'] for r in rows),sum(r['dl'] for r in rows));print(H)

w=csv.writer(open('out/added-deaths-and-sources-2016-2025.csv','w',newline=''));w.writerow('country,code,type,low,best,high,source_strength,what,source,link,more_links'.split(','))
for q in sorted(X,key=lambda q:-q[3]):w.writerow([nm[q[0]],q[0],XN[q[1]],q[2],q[3],q[4],'strong' if q[5] else 'weaker',q[6],q[7],q[8],' ; '.join(more(q))])
