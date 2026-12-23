import sys,csv
MODE=int(sys.argv[1]);W=1600;INK='#15191E';MUT='#5A636D';BG='#F7F9FA';o=[]
OUT='out/'+('peoples-killed-by-states-2016-2025-v2' if MODE==1 else 'justice-system-by-ethnicity-2016-2025')
esc=lambda s:str(s).replace('&','&amp;').replace('<','&lt;')
def tx(x,y,s,t,**a):o.append(f'<text x="{x:g}" y="{y:g}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
def bx(x,y,w,h,c):o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" fill="{c}"/>')
def ln(y,c='#CBD3DA'):o.append(f'<line x1="40" y1="{y}" x2="1560" y2="{y}" stroke="{c}"/>')
RED='#B8101C';ORG='#D9622B';GR='#DDE3E8'
o.append('<defs>'+''.join(f'<pattern id="h{i}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="{c}"/><rect width="2.2" height="6" fill="#FFFFFF"/></pattern>' for i,c in((0,RED),(1,ORG)))+'</defs>')
def foot(y,L,src):
  for l in L:
    cur=''
    for q in l.split():
      if len(cur)+len(q)>240:tx(40,y,11.5,cur,fill=MUT);y+=15.5;cur=''
      cur+=(' ' if cur else '')+q
    tx(40,y,11.5,cur,fill=MUT);y+=18
  tx(1560,y+8,13,src,text_anchor='end',font_weight=600,fill=INK);return int(y+30)
def sec(y,t,d):
  ln(y);bx(40,y+1,1520,34,'#E9EEF2');tx(52,y+24,17,t,font_weight=700,fill=INK);tx(52+len(t)*9.1+18,y+24,13,d,fill=MUT);return y+35
def head(T,S):
  bx(40,0,56,7,'#E0000C');tx(40,50,32,T,font_weight=700,fill=INK,letter_spacing='-0.5');tx(40,79,17.5,S,fill=MUT)
w='https://en.wikipedia.org/wiki/';LG=w+'List_of_genocides'
# group, responsible, years, best%, lo%, hi%, deaths text, weak, now, note, source, link
A=[('Masalit, Sudan','Sudan (Rapid Support Forces militia)','2023',4.2,3.4,5.1,'10,000–15,000',1,1,'One city only, El Geneina. The full toll is unknown','UN panel of experts','https://www.justiceinfo.net/en/127482-up-to-15000-dead-in-war-plagued-darfur-town-un-experts-say.html'),
('El Fasher, Sudan','Sudan (Rapid Support Forces militia)','Oct 2025, mostly Zaghawa and Fur',2.3,2.3,23,'6,000–60,000',1,1,'Share of the 260,000 people trapped in the city','UN Human Rights Office (low); UCDP (high)','https://www.nbcnews.com/world/africa/rsf-sudan-attack-death-toll-rcna259088'),
('Tigrayans','Ethiopia, with Eritrea','2020–22',1.4,1.4,5.3,'102,000–378,000',1,1,'Killings, hunger and lost health care','McGowan study; high Ghent University',w+'Casualties_of_the_Tigray_War'),
('Rohingya','Myanmar (army)','2017 onward',0.8,0.7,3.9,'9,400–43,000',1,1,'The low figure is one month. More than 700,000 fled','Doctors Without Borders survey','https://www.msf.org/myanmarbangladesh-msf-surveys-estimate-least-6700-rohingya-were-killed-during-attacks-myanmar'),
('Druze, Syria','Syria (government forces and tribal fighters)','July 2025',0.19,0.19,0.19,'1,342',0,1,'Killed in Sweida. Some were fighters','UN Commission of Inquiry via EUAA','https://www.euaa.europa.eu/syria-country-focus/273-druze'),
('Anglophone Cameroonians','Cameroon (army), and separatists','2016 onward',0.11,0.07,0.11,'4,100–6,000',1,1,'Both sides killed civilians. The split is not known','Minority Rights Group (high); UCDP (low)','https://minorityrights.org/communities/anglophones/'),
('Alawites, Syria','Syria (government-linked forces)','March 2025',0.08,0.05,0.1,'890–1,700',0,1,'Syrian inquiry counted 1,426 dead, mostly civilians','Syrian inquiry 1,426; SNHR; SOHR','https://www.aljazeera.com/news/2025/7/22/more-than-1400-killed-in-sectarian-violence-in-coastal-syria-report-finds'),
('Black and mixed-race Brazilians','Brazil (police)','2016–25',0.04,None,None,'about 48,000',1,1,'About 80% of roughly 60,000 police killings','Brazilian Forum on Public Security; my sum, two years estimated','https://forumseguranca.org.br/wp-content/uploads/2021/07/4-as-mortes-decorrentes-de-intervencao-policial-no-brasil-em-2020.pdf'),
('Black Americans','United States (police)','2016–25',0.007,None,None,'about 3,000',1,1,'My estimate from about 300 a year in 2022, 2024 and 2025','Mapping Police Violence','https://campaignzero.org/wp-content/uploads/campaign-zero-mpv-2024-fact-sheet.pdf')]
B=[('Palestinians in Gaza','Israel','Oct 2023 – Jan 2025',3.4,3.2,3.8,'75,200',0,1,'Survey of violent deaths. Health ministry: 72,063 to Feb 2026','Lancet Global Health survey','https://aljazeera.com/features/2026/2/18/gaza-death-toll-exceeds-75000-as-independent-data-verify-loss'),
('Yemenis','Saudi-led blockade and Yemen’s own side','2016–21',0.7,0.2,0.7,'67,000–223,000',1,1,'War famine; the two sides share responsibility','UNDP via de Waal','https://pmc.ncbi.nlm.nih.gov/articles/PMC11603759/'),
('Ukrainians','Russia','2016–25',0.3,None,None,'124,600',0,1,'About 80,000 were soldiers. Counts are likely low','UCDP','https://ucdp.uu.se'),
('Karabakh Armenians','Azerbaijan','2023',0.2,0.2,0.44,'240–530',1,1,'Attack only; high adds deaths while fleeing. Nearly all left','UCDP; Wikipedia',w+'Expulsion_of_Nagorno-Karabakh_Armenians'),
('Lebanese','Israel','2023–25',0.08,None,None,'4,750',0,1,'Includes Hezbollah fighters','UCDP','https://ucdp.uu.se'),
('Papuans, West Papua','Indonesia','2016–25',0.012,None,None,'about 300',1,1,'Includes fighters. About 105,000 people displaced','UCDP; Human Rights Monitor','https://humanrightsmonitor.org/reports/annual-report-2025-human-rights-and-conflict-in-west-papua/')]
A.sort(key=lambda r:-r[3]);B.sort(key=lambda r:-r[3])
if MODE==1:
  head('Which Peoples Lost the Largest Share to Killing, 2016–2025','Left bars: share of the people killed. Right bars: number of people killed. Both sections use exactly the same two scales.')
  import re
  BX,BW,DX,DW,DM=560,240,930,220,400000
  def rng(d):
    v=[float(q.replace(',','')) for q in re.findall(r'[\d,]+',d)];return v[0],v[-1]
  f=lambda v:f'{round(v,-3):,.0f}'
  def odds(p):
    n=100/p;k=1 if n<100 else 10 if n<1000 else 100 if n<10000 else 1000
    return f'1 in {round(n/k)*k:,}'
  tot=lambda D:[sum(rng(r[6])[i] for r in D) for i in(0,1)]
  for x,a,b in((40,'People',''),(275,'Responsible',''),(BX,'Share of the people killed','Thin line: lowest to highest estimate'),(DX,'Number of people killed','Dark: lowest count. Light: up to the highest'),(1320,'Good to know','')):
    tx(x,122,15,a,font_weight=700,fill=INK);tx(x,140,12,b,fill=MUT)
  bx(275,150,26,12,'url(#h1)');tx(307,160,11.5,'Weaker source or my estimate',fill=INK)
  for q in(0,2,4,6):tx(BX+q/6*BW,163,11,f'{q}%',fill=MUT,text_anchor='middle')
  for q in(0,200,400):tx(DX+q/400*DW,163,11,f'{q},000' if q else '0',fill=MUT,text_anchor='middle')
  def rows(y,D):
    for g,r,yr,p,lo,hi,d,wk,now,nt,s,l in D:
      ln(y);tx(40,y+21,14.5,g,font_weight=700,fill=INK);tx(40,y+38,12,yr,fill=MUT);tx(275,y+28,13,r,fill=INK)
      bx(BX,y+12,BW,20,GR);bx(BX,y+12,max(p/6*BW,.5),20,'url(#h1)' if wk else ORG)
      if lo is not None and hi>lo:
        a,b=BX+lo/6*BW,BX+min(hi,6)/6*BW;bx(a,y+36,max(b-a,1),2,INK)
        if hi>6:tx(b-2,y+48,10.5,f'up to {hi}%',text_anchor='end',fill=INK)
      tx(BX+BW+10,y+21,14,f'{p:g}%',font_weight=700,fill=INK);tx(BX+BW+10,y+38,12,odds(p),fill=MUT)
      a,b=rng(d);bx(DX,y+12,DW,20,GR);bx(DX,y+12,b/DM*DW,20,'#A9BCD6');bx(DX,y+12,max(a/DM*DW,.5),20,'#34588C')
      tx(DX+DW+10,y+27,13,d,font_weight=700,fill=INK)
      c='';L=[]
      for q in nt.split():
        if len(c)+len(q)>37:L.append(c);c=''
        c+=(' ' if c else '')+q
      L.append(c)
      for i,q in enumerate(L):tx(1320,y+(27 if len(L)==1 else 20)+i*15,12,q,fill=MUT)
      y+=50
    a,b=tot(D);ln(y,INK);bx(40,y+1,1520,44,'#F0F3F6');tx(40,y+28,15,'Total of this section',font_weight=700,fill=INK)
    tx(DX+DW+10,y+28,15,f(a)+'–'+f(b),font_weight=700,fill=INK);tx(DX-10,y+28,13,'People killed, all rows above added up',text_anchor='end',fill=MUT)
    return y+45
  y=sec(176,'By their own country’s side','A government, army, police force or militia killing people of its own country');y=rows(y,A)
  y=sec(y+14,'By another country or an occupier','A foreign state, or one ruling over that people’s homeland, killing or starving them');y=rows(y,B);ln(y)
  y+=34;tx(40,y,20,'Which peoples are shrinking fastest now',font_weight=700,fill=INK);tx(840,y,20,'Who caused the most of these deaths',font_weight=700,fill=INK);y+=25
  T=['Largest shares killed: the Masalit in Sudan (about 4%, one city), Palestinians in Gaza (3.4%),','people in El Fasher, Sudan (2.3% or more) and Tigrayans (1.4–5.3%). The ranges overlap, so','the order is not certain. If the highest El Fasher count is right, it is first by far.',
  'Some peoples are losing their homeland or births instead:',
  '•  Armenians of Nagorno-Karabakh: about 100,000, nearly all, left in 2023 after Azerbaijan’s','    blockade and attack.',
  '•  Rohingya: more than 700,000 of 1.0–1.3 million fled Myanmar after August 2017.',
  '•  Uyghurs in China: Xinjiang’s birth rate fell 49% from 2017 to 2019 under forced birth','    control (ASPI).']
  for i,l in enumerate(T):tx(40,y+i*20,13,l,fill=INK)
  U=[('Ethiopia and Eritrea','102,000–378,000','Tigrayans'),('Saudi Arabia and Yemen’s sides','67,000–223,000','Yemenis'),('Russia','124,600','Ukrainians'),('Israel','about 80,000','Palestinians in Gaza, Lebanese'),('Sudan (Rapid Support Forces)','16,000–75,000','Masalit, Zaghawa, Fur'),('Brazil (police)','about 48,000','Black and mixed-race people'),('Myanmar','9,400–43,000','Rohingya'),('Cameroon, both sides','4,100–6,000','English speakers'),('United States (police)','about 3,000','Black people'),('Syria','2,200–3,000','Druze, Alawites')]
  for i,(a,b,c) in enumerate(U):tx(840,y+i*20,13,a,font_weight=700,fill=INK);tx(1230,y+i*20,13,b,text_anchor='end',fill=INK);tx(1255,y+i*20,13,c,fill=INK)
  y+=10*20+22
  H=foot(y,['How to read it: a bar twice as long means twice as much, in either section. Very small shares look empty because they are that small next to the largest; the “1 in” number gives their size. Share killed is deaths from 2016 to 2025 divided by the size of that people, in that place, before the killing. For El Fasher it is the 260,000 people still in the city; 1.1 million lived there before the war. The Papuan population is from the 2010 census, the latest found.',
  'A small people can rank above a larger one that lost more lives. Ukraine lost about 124,600 people, the largest firm count here, but that is 0.3% of its population. Section totals cover only the cases shown. Yemen’s total sits in the second section although Yemen’s own sides share the blame. The Gaza, Ukraine, Karabakh, Lebanon, Druze and Papua totals include fighters.',
  'Papuans are Indonesian citizens. They are in the second section because Indonesia took over their homeland. Yemen’s famine deaths are not split between the Saudi-led blockade and the Yemeni sides.',
  'This is a selection, not a complete list: 15 cases with both a death estimate and a population size. Left out because one of the two was missing: Hema in DR Congo, Hazaras in Afghanistan (killed by Islamic State, not a state), Kurds in Turkey, Syria and Iraq, Amhara and Oromo in Ethiopia, Fulani in the Sahel, Baloch in Pakistan, and groups in South Sudan and northeast Nigeria.'],
  'Sources: UN, UCDP, MSF, The Lancet Global Health, EUAA, UNDP, Mapping Police Violence, Brazilian Forum on Public Security, ASPI (full list in the data file)')
  w_=csv.writer(open(OUT+'-data.csv','w',newline=''));w_.writerow('section,people,responsible,years,share_killed_pct,low_pct,high_pct,deaths,weaker_source,since_2016,note,source,link'.split(','))
  for n,D in(('own side',A),('other state or empire',B)):
    for r in D:w_.writerow([n,*r])
else:
  head('Crime, Police and Prison by Ethnic Group in Six Countries, 2016–2025','For each country, how much of each number is one minority group. The black line marks the group’s share of the population.')
  C=[('United States','Black people',12.5,[('28.9',28.9,'violent offenders, 2018','as described by victims'),(None,0,'No national figure',''),('33',33,'of state and federal prisoners','2023'),('26.5',26.5,'killed by police, 2025','where race is known'),('52.5',52.5,'of homicide victims','2024')]),
  ('England and Wales','Black people',4,[('14',14,'of homicide suspects convicted','2019–22'),('79 vs 85',None,'% convicted when charged','Black vs white, 2017'),('12',12,'of prisoners','2025'),(None,0,'No share found',''),('39.8 vs 8.5',None,'homicide victims per million','Black vs white, 2021–24')]),
  ('Australia','Aboriginal and Torres Strait Islander',3.8,[('25',25,'of homicide offenders','2024–25'),(None,0,'No comparison found',''),('37',37,'of prisoners','2025'),('27',27,'of deaths in police custody','or operations, 6 of 22, 2024–25'),('19',19,'of homicide victims','2024–25')]),
  ('New Zealand','Māori',17.8,[('41',41,'of people police acted against','2016–17'),(None,0,'No figure since 2016',''),('52',52.3,'of prisoners','2025'),('39',39.1,'of people shot dead by police','9 of 23 known, 2016–25'),('33',32.7,'of homicide victims','206 of 630, 2016–23')]),
  ('Canada','Indigenous peoples',5,[('33',33,'of homicide accused','2023'),('About equal',None,'chance of being found guilty','vs white accused, 2016–21'),('29',29,'of federal offenders','2022–23'),(None,0,'No figure for 2016–25 alone',''),('30',30,'of homicide victims','2024')]),
  ('Brazil','Black and mixed-race people',55.5,[(None,0,'No national figure',''),(None,0,'No national figure',''),('69',69.1,'of prisoners','2023'),('82',82,'of people killed by police','2025'),('80',79.7,'of violent death victims','2025')])]
  HX=[250,515,780,1045,1310];HW=215
  for x,t,s in zip(HX,('Crime','Conviction','Prison','Killed by police','Victims of killing'),('Offenders or suspects','Found guilty once charged','People locked up','Or died in police hands','People murdered')):tx(x,122,15,t,font_weight=700,fill=INK);tx(x,140,12,s,fill=MUT)
  y=160
  for n,g,p,cs in C:
    ln(y);tx(40,y+27,16,n,font_weight=700,fill=INK)
    a=g.split(' and ') if len(g)>30 else [g]
    for i,q in enumerate(a):tx(40,y+46+i*15,12.5,q+(' and' if i<len(a)-1 else ''),fill=INK)
    tx(40,y+46+len(a)*16,12,f'{p:g}% of the population',fill=MUT)
    for x,(v,b,t1,t2) in zip(HX,cs):
      if v is None:tx(x,y+36,12.5,t1,fill=MUT);tx(x,y+52,12,t2,fill=MUT);continue
      if b is None:tx(x,y+36,17,v,font_weight=700,fill=INK)
      else:
        bx(x,y+18,HW-50,20,GR);bx(x,y+18,b/100*(HW-50),20,RED if x==HX[3] else '#4A6FA5');bx(x+p/100*(HW-50)-1,y+14,2.5,28,INK);tx(x+HW-42,y+34,15,v+'%',font_weight=700,fill=INK)
      tx(x,y+58,12,t1,fill=INK);tx(x,y+74,12,t2,fill=MUT)
    y+=94
  ln(y);y+=34
  tx(40,y,20,'What it shows',font_weight=700,fill=INK);tx(840,y,20,'What it does not show',font_weight=700,fill=INK);y+=25
  L=['In all six countries the group is a larger share of prisoners than of the population, and in','the four with figures, a larger share of deaths at the hands of police.','Police in the US kill Black people at 2.6 times the white rate, Native Americans at 3 times','and Pacific Islanders at 5.5 times (2025).','Recorded crime is higher too, and so is being a victim. In the US, Black people are 12.5% of','the population and 52.5% of homicide victims.','In England and Wales, Black defendants were convicted less often than white ones, but got','longer sentences on average (28.6 months against 18.4, for serious offenses in 2024).']
  R=['Higher crime numbers do not mean ethnicity causes crime. These figures are not adjusted for','age, poverty, place or type of offense, which all affect them.','Arrests and convictions also measure what police and courts do. In Canada, Indigenous people','were convicted about as often as white people once charged, but Inuit 17–20% more often.','Prison and police numbers are far smaller than the mass killings in the other chart. US police','killed at least 300 Black people in 2025, about 7.5 per million.','Countries record ethnicity differently, so compare within a row, not between rows. France and','many others do not publish these numbers.']
  for i,(a,b) in enumerate(zip(L,R)):tx(40,y+i*20,13,a,fill=INK);tx(840,y+i*20,13,b,fill=INK)
  y+=8*20+20
  H=foot(y,['US: Bureau of Justice Statistics (offenders and population 2018, prisoners 2023, homicide victims 2024) and Mapping Police Violence 2025, where 180 of 1,314 deaths have no race recorded. No national conviction rate by race was found. Offender figures are for nonfatal violent crime.',
  'England and Wales: Ministry of Justice 2022 and 2024, Ethnicity Facts and Figures 2017, homicide statistics to March 2024. Australia: Australian Bureau of Statistics 2025, Australian Institute of Criminology 2024–25. In prison, Indigenous people died at a lower rate than others (0.15 against 0.22 per 100 prisoners), but there are far more of them there for their population.',
  'New Zealand: Ministry of Justice, Department of Corrections, RNZ, NZ Police list of firearm deaths; 3 of 26 deaths since 2016 have unknown ethnicity. Homicide victims include the 51 people killed in the 2019 Christchurch mosque attacks. Canada: Department of Justice, Statistics Canada; guilty rates are adjusted for offense severity. Population shares differ slightly by source (5–6% in Canada).',
  'Brazil: Brazilian Forum on Public Security yearbooks; population from the 2022 census.'],
  'Every figure falls between 2016 and 2025, but the years differ by cell. Sources: BJS, Mapping Police Violence, UK Ministry of Justice, ABS, AIC, NZ Police, Statistics Canada, Brazilian Forum on Public Security')
  w_=csv.writer(open(OUT+'-data.csv','w',newline=''));w_.writerow(['country','group','population_share_pct','measure','value','share_pct','what','detail'])
  for n,g,p,cs in C:
    for m,(v,b,t1,t2) in zip(('crime','conviction','prison','killed by police','homicide victims'),cs):w_.writerow([n,g,p,m,v or 'not available',b if v and b else '',t1,t2])
open(OUT+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter, Helvetica, Arial, sans-serif"><rect width="{W}" height="{H}" fill="{BG}"/>'+'\n'.join(o)+'</svg>')
print('T',tot(A),tot(B)) if MODE==1 else 0
print(H)
