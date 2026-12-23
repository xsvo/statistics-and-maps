from calc import *
import csv
from mus import ideo_m
p=run(ov=ideo_m);W=1600;INK='#15191E';MUT='#5A636D';BG='#F7F9FA';o=[]
COLS={'Communist':'#C8102E','Fascist':'#4A2C1A','Islamic rule':'#0E8A4B','Democracy':'#1387B8','Monarchy':'#7B3FBF','Other authoritarian':'#9AA4AE','Christian':'#0B4FC4','Muslim':'#08702F','Unaffiliated':'#9C8455','Hindu':'#B8156F','Buddhist':'#D95F00','Other':'#2BA5A0','Jewish':'#6A2BC0'}
NM={'Democracy':'Liberal and electoral democracy','Islamic rule':'Muslim-majority countries','Communist':'Communist','Fascist':'Fascist and Nazi','Monarchy':'Ruling monarchy','Other authoritarian':'Other military or authoritarian','Other':'Folk and other religions'}
SH={'Islamic rule':'Muslim-majority','Democracy':'Democracy','Other authoritarian':'Other authoritarian','Other':'Folk and other'}
esc=lambda s:str(s).replace('&','&amp;').replace('<','&lt;')
def tx(x,y,s,t,**a): o.append(f'<text x="{x:g}" y="{y:g}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
def ln(y): o.append(f'<line x1="40" y1="{y}" x2="1560" y2="{y}" stroke="#CBD3DA"/>')
def bx(x,y,w,h,c,t=''): o.append(f'<rect x="{x:.2f}" y="{y:g}" width="{max(w,.4):.2f}" height="{h}" fill="{c}"><title>{esc(t)}</title></rect>')
TT='Deaths Under Religions and Political Ideologies, 1900–2025'
bx(40,0,56,7,'#E0000C');tx(40,50,32,TT,font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,79,18,'Deaths caused by governments, evened out for how long each type was in power. Each bar adds up to 100%.',fill=MUT)
tx(40,102,13.5,'Deaths count under the government held responsible, not where they happened, and each is counted once. A long bar segment shows what governments of that type did. It does not show that the ideology or religion was the reason.',fill=MUT)
A=('battle','delib');B=A+('disputed',)
fm=lambda v:f'{v/1e6:.1f}M' if v>=1e6 else f'{v/1e6:.2f}M' if v>=1e4 else '0' if v<50 else f'{round(v,-2):,.0f}'
fy=lambda v:f'{round(v,-3):,.0f}' if v>=1e4 else f'{round(v,-2):,.0f}'
pp=lambda v:f'{v:,.0f}' if v>=10 else f'{v:.1f}'
LAB={'Nazi killing: Holocaust, Soviet prisoners, reprisals':'the Holocaust and other Nazi killing','Japanese killing of civilians and prisoners':'Japanese killing of civilians','Armenian, Assyrian and Greek genocides':'Armenian, Assyrian and Greek genocides'}
DR={'Communist':'Mao’s China 10.0M, Eastern Front 3.3M, Khmer Rouge 1.2M','Fascist':'Nazi Germany: 11.0M killed, 8.4M in WWII battles','Islamic rule':'Turkey 1915–23, Iran–Iraq war, Indonesia 1965–66','Democracy':'WWII 2.3M, WWI 2.1M, bombing 0.9M','Monarchy':'WWI 6.3M, Tsarist Russia 0.5M','Other authoritarian':'Imperial Japan 6.0M, WWII, Rwanda 0.8M',
'Christian':'Nazi Germany, WWI, Soviet Union to 1944, Rwanda','Muslim':'Turkey 1915–23, Iran–Iraq war, Indonesia 1965–66','Unaffiliated':'Vietnam and Korean wars, Soviet Union from 1945','Hindu':'India (Kashmir, Punjab) and Nepal','Buddhist':'Khmer Rouge 1.2M, Burma 0.3M','Other':'China to 2009 (Mao 10.0M), Imperial Japan 6.0M','Jewish':'Israel only: wars with neighbors, Gaza'}
DI={'Communist':'China 1959–61: 28.7M','Fascist':'Greece 1941–44','Islamic rule':'Biafra, Sudan','Democracy':'India under Britain, Congo','Monarchy':'Ethiopia, Portugal','Other authoritarian':'Java, Vietnam, Henan','Christian':'Soviet famines, British India','Muslim':'Biafra, Sudan','Unaffiliated':'North Korea, USSR 1946–47','Hindu':'none recorded','Buddhist':'Cambodia','Other':'China 1959–61: 28.7M','Jewish':'none recorded'}
out=csv.writer(open('out/deaths-by-ideology-and-religion-v3-summary.csv','w',newline=''));out.writerow('panel,group,years_in_power,person_years_billion,battle_best,deliberate_best,disputed_best,battle_plus_deliberate_low,battle_plus_deliberate_high,with_disputed_low,with_disputed_high,share_pct_per_year_in_power,share_pct_per_year_with_disputed,share_pct_per_person,deaths_per_year_in_power,deaths_per_100k_person_years'.split(','))
def panel(y,w,G,title,sub):
  X,PY,Y,Q,SY=p[w];S=lambda g,k,j=1:sum(X[g][q][j] for q in k)
  tx(40,y,21,title,font_weight=700,fill=INK)
  for s in sub:y+=20;tx(40,y,13.5,s,fill=MUT)
  y+=24;lx=40
  for g in G:
    bx(lx,y-11,12,12,COLS[g]);n=NM.get(g,g);tx(lx+18,y,13,n,font_weight=600,fill=INK);lx+=18+len(n)*7.4+26
  y+=16;res={}
  for (l1,l2,k,per) in (('Per year in power','battle deaths and deliberate killing',A,'y'),('Per year, adding famine','plus forced labor and deportation',B,'y'),('Death rates per person, compared','a rate, not a share of all deaths',A,'p')):
    v={g:S(g,k)/(Y[g] if per=='y' else PY[g]) for g in G};t=sum(v.values());x=290;BW=1270
    tx(40,y+19,14.5,l1,font_weight=700,fill=INK);tx(40,y+36,12,l2,fill=MUT)
    od=sorted(G,key=lambda g:-v[g]);res[l1]={g:100*v[g]/t for g in G}
    for g in od:
      q=v[g]/t;ww=q*BW;bx(x,y,ww-1.5 if ww>4 else ww,44,COLS[g],f'{NM.get(g,g)}: {q*100:.1f}%');n=SH.get(g,g);tc=INK if g in('Other authoritarian','Unaffiliated','Other') else '#FFFFFF'
      lab=f'{q*100:.0f}%' if q>=.0095 else f'{q*100:.1f}%'
      if ww>len(n)*7.6+16:tx(round(x+9,1),y+19,13.5,n,font_weight=700,fill=tc);tx(round(x+9,1),y+36,13.5,lab,fill=tc)
      elif ww>30:tx(round(x+ww/2-.7,1),y+27,12.5,lab,text_anchor='middle',font_weight=600,fill=tc)
      x+=ww
    y+=56
  y+=14
  H=[(40,'Group','start'),(385,'Years in power','end'),(475,'Battle deaths','end'),(570,'Deliberate','end'),(672,'Famine, forced','end'),(800,'Deaths per year','end'),(975,'Per 100,000 people','end'),(1000,'What drives it','start'),(1360,'Largest famine or labor toll','start')]
  H2={570:'killing',672:'labor (disputed)',800:'in power',975:'governed, a year (low–high)'}
  for x,t,a in H:tx(x,y,12,t,text_anchor=a,font_weight=700,fill=INK)
  for x,t in H2.items():tx(x,y+15,11.5,t,text_anchor='end',fill=MUT)
  y+=24;ln(y)
  for g in sorted(G,key=lambda g:-S(g,A)/Y[g]):
    y+=24;bx(40,y-11,12,12,COLS[g]);tx(59,y,13.5,NM.get(g,g),font_weight=600,fill=INK)
    a,b,c=(X[g][k][1] for k in B);r=lambda j:1e5*S(g,A,j)/PY[g]
    for x,t in((385,Y[g]),(475,fm(a)),(570,fm(b)),(672,fm(c)),(800,fy(S(g,A)/Y[g]))):tx(x,y,13,t,text_anchor='end',fill=INK)
    rg=f' ({pp(r(0))}–{pp(r(2))})' if pp(r(0))!=pp(r(2)) else ''
    o.append(f'<text x="975" y="{y}" font-size="13" text-anchor="end" fill="{INK}">{pp(r(1))}<tspan fill="{MUT}">{rg}</tspan></text>')
    tx(1000,y,12,DR[g],fill=INK);tx(1360,y,12,DI[g],fill=MUT)
    y+=8;ln(y)
    out.writerow([w=='i' and 'ideology' or 'religion',NM.get(g,g),Y[g],round(PY[g]/1e9,2)]+[round(v) for v in(a,b,c,S(g,A,0),S(g,A,2),S(g,B,0),S(g,B,2))]+[round(res[k][g],2) for k in res]+[round(S(g,A)/Y[g]),round(r(1),2)])
  return y
y=panel(140,'i',GI,'By ideology, with all Muslim-majority countries as one group',['Every country where Islam is the largest religion is in the Muslim-majority group, whatever type of government it had: 53 states over the period, including the Ottoman Empire, Iran, Pakistan, Indonesia and Nigeria.','The other groups hold all remaining countries, so no death is counted twice in this panel. Colonies count with the empire that ruled them.'])
y=panel(y+46,'r',GR,'By largest religion in the governing country',['All the large groups were in power for the whole period, so evening out time changes little here and the per-person bar says more. Many of these governments were not religious, and several were hostile to religion.'])
y+=32
N=['How to read it: the two panels sort the same deaths in two ways, so never add them together. “Years in power” counts years when at least one such government existed. Fascist rule leads because it lasted 24 years and includes most of World War II in Europe. Its per-person figure is overstated, since occupied countries are not in its population.',
'Why 1900: records of who killed civilians, government by government, start there. Earlier centuries have wars listed from 1816 but no comparable record of civilian killings, so including them would favor older rulers. These are best scholarly estimates, a looser rule than the independent-source test in the 1989–2025 chart.',
'Battle deaths: each side’s losses are assigned to the governments they were fighting. The two world wars are split by front, which is an approximation. From 1989 they include civilians caught in the fighting, split evenly between the two sides because UCDP does not say who killed them, so Israel’s toll in Gaza is probably too low; before 1989 most are missing. Deaths caused by rebels and militias, about 5 million, are left out.',
'Weakest parts: China under Mao, Imperial Japan and the famines, where estimates differ by two to four times. Famine and forced labor are shown apart because historians disagree on intent, for communist and colonial rule alike. Starvation of Soviet prisoners and Leningrad is counted as Nazi killing. The low and high ranges cover civilian tolls more than battle deaths.',
'Tests on ideology: fascist rule stays first per year at low, best and high figures. Communist rule is second at every estimate, by a wide margin once famine is added. Imperial Japan is not counted as fascist here; counting it would raise fascist rule from 65% to about 75%. Governments run by Islamic religious authority, such as Iran since 1979, caused about 0.6M of the Muslim-majority group’s 6.0M deaths, or 11 per 100,000 people a year.',
'Tests on religion: the Soviet Union counts as Christian-majority to 1944 and unaffiliated after. Counting it as unaffiliated from 1918 lowers Christian from 56% to 50%, and with famine added puts folk and other religions first. The per-person order changes between low and high estimates. The Jewish group is one small country, and would rank first per person if all civilians in its wars since 1989 were assigned to Israel.',
'Records: Correlates of War (wars to 1988, population, religion to 2009); UCDP (1989–2025); Targeted Mass Killing (1946–88); V-Dem; Pew (religion from 2010). Before 1946 and for famines: Snyder, Rummel, Wheatcroft, Ellman and others, several taken from Wikipedia summaries. Communist, fascist and monarchy lists were coded by hand; see the data files.']
for s in N:
  cur=''
  for q in s.split():
    if len(cur)+len(q)>248:tx(40,y,11.5,cur,fill=MUT);y+=15.5;cur=''
    cur+=(' ' if cur else '')+q
  tx(40,y,11.5,cur,fill=MUT);y+=18.5
tx(1560,y+6,13,'Sources: Correlates of War, UCDP, Targeted Mass Killing, V-Dem & Pew Research Center',text_anchor='end',font_weight=600,fill=INK);H=int(y+28)
open('out/deaths-by-ideology-and-religion-v3.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter, Helvetica, Arial, sans-serif"><title>{TT}</title><rect width="{W}" height="{H}" fill="{BG}"/>'+'\n'.join(o)+'</svg>')
w=csv.writer(open('out/deaths-by-government-events-v3.csv','w',newline=''));w.writerow(['kind','government','cow_code','first_year','last_year','group_at_start','largest_religion_at_start','low','best','high','event','source'])
for r in sorted(REC,key=lambda r:-r['be']):
  if r['b']>=r['a']:w.writerow([{'battle':'battle deaths','delib':'deliberate killing','disputed':'famine, forced labor, deportation (disputed)'}[r['kind']],NAME.get(r['c'],{344:'Croatia (Ustashe)'}.get(r['c'],r['c'])),r['c'],r['a'],r['b'],NM.get(ideo_m(r['c'],r['a']),ideo_m(r['c'],r['a'])),relg(r['c'],r['a']) or '',round(r['lo']),round(r['be']),round(r['hi']),r['lab'],r['src']])
w=csv.writer(open('out/government-types-by-year-v3.csv','w',newline=''));w.writerow(['country','cow_code','from','to','ideology'])
for c in sorted(POP):
  ys=sorted(POP[c]);s=None
  for y_ in ys+[None]:
    k=NM.get(ideo_m(c,y_),ideo_m(c,y_)) if y_ else None
    if s and (k!=s[1] or y_!=pv+1):w.writerow([NAME.get(c,c),c,s[0],pv,s[1]]);s=None
    if y_ and not s:s=(y_,k)
    pv=y_
print(round(sum(v for k,v in NONGOV.items() if k in('ext','civ','ucdp rebels','nonstate89','osv89'))/1e6,2));print(H)
