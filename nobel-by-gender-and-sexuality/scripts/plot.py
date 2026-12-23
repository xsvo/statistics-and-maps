import sys,csv
sys.path.insert(0,'.')
from count import *
OUT=sys.argv[1];INK='#15191E';MUT='#5A636D';BG='#F7F9FA';o=[];CSVR=[]
esc=lambda s:str(s).replace('&','&amp;').replace('<','&lt;')
def tx(x,y,s,t,**a):o.append(f'<text x="{x:g}" y="{y:g}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
def ln(y):o.append(f'<line x1="40" y1="{y}" x2="1560" y2="{y}" stroke="#CBD3DA"/>')
def bx(x,y,w,h,c,t=''):o.append(f'<rect x="{x:.2f}" y="{y:g}" width="{max(w,.6):.2f}" height="{h}" fill="{c}">'+(f'<title>{esc(t)}</title>' if t else '')+'</rect>')
COL={'Men':'#0f7c8a','Women':'#ee7fac','Trans men':'#f2a600','Trans women':'#6a4ce2','Non-binary':'#5F6B7A','Trans and non-binary':'#8a5a2b','Not LGBTIQ+':'#a9b4bf',
'Straight, men':'#257de0','Straight, women':'#86b6f4','Gay man':'#008a17','Lesbian':'#5fbe72','Bisexual man':'#6a4ce2','Bisexual woman':'#a897f2','Asexual by action, men':'#c97a00','Asexual by action, women':'#f7c548'}
WH={'#8a5a2b','#0f7c8a','#257de0','#008a17','#6a4ce2','#5F6B7A'}
LB={'Straight, men':'Straight men','Straight, women':'Straight women','Gay man':'Gay men','Lesbian':'Lesbian women','Bisexual man':'Bisexual men','Bisexual woman':'Bisexual women','Asexual by action, men':'Asexual by action, men','Asexual by action, women':'Asexual by action, women'}
lb=lambda g:LB.get(g,g)
o.append('<defs>'+''.join(f'<pattern id="h{c[1:]}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="{c}"/><rect width="2" height="7" fill="#FFFFFF"/></pattern>' for c in set(COL.values()))+'</defs>')
X0,BW=430,1130
def exact(sh):
  """Round shares to one decimal so that they add up to exactly 100.0."""
  t=sum(sh.values());v={g:1000*x/t for g,x in sh.items()};n={g:int(x) for g,x in v.items()}
  for g in sorted(v,key=lambda g:n[g]-v[g])[:1000-sum(n.values())]:n[g]+=1
  return {g:x/10 for g,x in n.items()}
def title(y,name,sub):
  ln(y);tx(40,y+29,16,name,font_weight=700,fill=INK)
  for i,l in enumerate(sub):tx(40,y+48+i*16,12.5,l,fill=MUT)
def cap(y,tag,text):
  """Caption above a bar: a filled ACTUAL tag or an outlined ADJUSTED tag, then what it counts."""
  w=66 if tag=='ACTUAL' else 80
  o.append(f'<rect x="{X0}" y="{y}" width="{w}" height="18" rx="3" fill="{INK if tag=="ACTUAL" else "none"}" stroke="{INK}"/>')
  tx(X0+w/2,y+13,11,tag,text_anchor='middle',font_weight=700,fill='#FFFFFF' if tag=='ACTUAL' else INK);tx(X0+w+9,y+13.5,12.5,text,fill=INK)
def notes(y,L):
  for i,l in enumerate(L):tx(X0,y+13+i*16,12.5,l,fill=MUT)
  return y+16*len(L)+(4 if L else 0)
def row(sec_,name,ver,g,share,num,unit):CSVR.append([sec_,name,ver,lb(g),share,num,unit])
def full(y,sec_,name,ver,order,sh,num,unit,hatch=False,note=()):
  """One bar whose pieces add up to exactly 100.0%."""
  sh=exact(sh);assert round(sum(sh.values()),1)==100
  x=X0
  for g in order:
    v=sh.get(g,0);row(sec_,name,ver.lower(),g,v,num.get(g,''),unit)
    if v<=0:continue
    w=v/100*BW;c=COL[g];bx(x,y,w-(2 if w>4 else 0),30,f'url(#h{c[1:]})' if hatch else c,f'{lb(g)}: {v:.1f}%')
    if w>=(48 if hatch else 40):
      if hatch:bx(x+w/2-24,y+5,46,20,c)
      tx(round(x+w/2-1,1),y+20,14,f'{v:.1f}%',text_anchor='middle',font_weight=700,fill='#FFFFFF' if c in WH else INK)
    x+=w
  small=[f'{lb(g)} {sh[g]:.1f}%' for g in order if 0<sh.get(g,0) and sh[g]/100*BW<(48 if hatch else 40)]
  return notes(y+33,list(note)+(['Too thin to label: '+' · '.join(small)] if small else []))
def groups(y,sec_,name,d,unit,note=(),top=30):
  """One separate bar per group on a 0 to top% scale. These do not add up to 100%."""
  X=X0+170;W=BW-230
  for g,v in d.items():
    row(sec_,name,'adjusted',g,'',v,unit);tx(X-10,y+14,13,lb(g),text_anchor='end',fill=INK)
    bx(X,y,W,19,'#E9EEF2');bx(X,y,v/top*W,19,COL[g],f'{lb(g)}: {v}%');tx(X+v/top*W+8,y+14.5,13.5,f'{v}%',font_weight=700,fill=INK);y+=24
  return notes(y,note)
SAME='Not a head count. Each group’s share if all the groups had the same number of people.'
def pair(y,sec_,name,sub,order,num,pop,actual,unit,hatch=False,n1=(),n2=()):
  """Actual counts or shares, then the same divided by each group's share of the population."""
  title(y,name,sub);y+=14
  cap(y,'ACTUAL',actual);y=full(y+24,sec_,name,'actual',order,sc({g:num.get(g,0) for g in order}),num,unit,hatch,n1)+8
  adj={g:num.get(g,0)/pop[g] for g in order}
  cap(y,'ADJUSTED',SAME);return full(y+24,sec_,name,'adjusted',order,sc(adj),{g:round(v,3) for g,v in adj.items()},unit+' per 1% of population',hatch,n2)+10
def one(y,sec_,name,sub,order,sh,text,unit,n=()):
  title(y,name,sub);y+=14;cap(y,'ACTUAL',text);return full(y+24,sec_,name,'actual',order,sh,{g:round(v,2) for g,v in sh.items()},unit,False,n)+10
sc=lambda r:{k:100*v/sum(r.values()) for k,v in r.items()}
f=lambda d,p='':p+' · '.join(f'{lb(k)} {v:,}' for k,v in d.items())
def sec(y,t,d,order):
  ln(y);bx(40,y+1,1520,36,'#E9EEF2');tx(52,y+25,18,t,font_weight=700,fill=INK);tx(52+len(t)*10.4+22,y+25,13.5,d,fill=MUT)
  x=X0;y+=46
  for g in order:
    s=lb(g)
    if x+len(s)*7.4+20>1565:x=X0;y+=22
    bx(x,y,13,13,COL[g]);tx(x+18,y+11.5,13,s,fill=INK,font_weight=600);x+=len(s)*7.4+42
  return y+24
T1='Nobel Prizes and STEM Output, by Gender and Sexuality'
bx(40,0,56,7,'#E0000C');tx(40,52,32,T1,font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,82,18,'Each measure is shown twice: the actual numbers first, then adjusted for how many people are in each group.',fill=MUT)
tx(40,108,14,'Actual = who the winners or workers really are. Adjusted = how well each group does for its size, which is never a head count. Full-width bars add up to 100%. Separate bars show a rate within each group and don’t.',fill=INK)
bx(40,121,30,13,'url(#h257de0)');tx(78,132,13,'Diagonal lines: too few winners to trust, or winners whose sexuality was hidden and is undercounted',fill=INK)
# ---- gender
GO=['Men','Women'];P={'Men':50.3,'Women':49.7};S='Men and women'
y=sec(150,S,'Strong data. The two groups are almost the same size, so actual and adjusted come out nearly equal.',GO)
y=one(y,S,'For comparison: population',['World'],GO,P,'Share of the world’s people','% of people')
def nb(y,name,sub,k,extra=()):
  d={'Men':AW[k+('male',)],'Women':AW[k+('female',)]}
  return pair(y,S,name,sub,GO,d,P,f(d,'Prizes won: '),'prizes',n1=extra)
y=nb(y,'Nobel Prizes, 2016–2025',['World. All six prizes'],('2016','all'))
y=nb(y,'Nobel science prizes, 2016–2025',['World. Physics, chemistry, medicine'],('2016','sci'))
pw=lambda c:f"{AW['1901',c,'female']} of {AW['1901',c,'female']+AW['1901',c,'male']}"
y=nb(y,'Nobel Prizes, 1901–2025',['World. All six prizes'],('1901','all'),[f"Women by prize: peace {pw('Peace')} · literature {pw('Literature')} · medicine {pw('Physiology or Medicine')} · chemistry {pw('Chemistry')} · economics {pw('Economic Sciences')} · physics {pw('Physics')}"])
y=pair(y,S,'Active researchers',['World. All fields, 2022'],GO,{'Men':59,'Women':41},P,'Men 59% · Women 41%. The source gives shares only, not the number of people.','% of researchers',n1=['In physical sciences women are 33%. In 2001 women were 28% of all researchers.'])
y=pair(y,S,'Most-cited scientists',['World. Top 2% for citations in a year'],GO,{'Men':101918,'Women':31725},P,'Scientists: Men 101,918 · Women 31,725','scientists',n1=['Another 61,672 had names that could not be sorted and are left out.'])
y=pair(y,S,'Inventors on world patents',['World. International applications, 2024'],GO,{'Men':82,'Women':18},P,'Men 82% · Women 18%. The source gives shares only, not the number of people.','% of inventors',n1=['In 2014 women were 12%.'])
# ---- trans
NO=['Trans and non-binary','Not LGBTIQ+'];TO=['Men','Women','Trans men','Trans women','Non-binary'];S='Trans and non-binary: Canada and New Zealand only'
y=sec(y+18,S,'Not world figures. No Nobel winner is publicly known to be trans or non-binary: 0 of 990.',TO+NO)
C={'Men':11.4,'Women':3.8,'Trans men':6.3,'Trans women':6.4,'Non-binary':10.6}
# Employees aged 18-64 not in school (weighted), 2021 census: people in group, and share in natural and applied science jobs
CW={'Men':(6287510,.1470),'Women':(5461620,.0525),'Trans men':(8790,.0876),'Trans women':(10120,.1008)}
E={k:a*b for k,(a,b) in CW.items()};E['Non-binary']=4740*.2110+9730*.0802
E={k:round(v,-1) for k,v in E.items()};tn=100*sum(E[k] for k in TO[2:])/sum(E.values());N1='Canada: science and tech workers'
title(y,N1,['Canada only. 2021 census.','Men and women here means not trans']);y+=14
cap(y,'ACTUAL','Workers: '+' · '.join(f'{lb(k)} {v:,.0f}' for k,v in E.items()))
y=full(y+24,S,N1,'actual',TO,sc(E),{k:int(v) for k,v in E.items()},'estimated workers, employees 18-64',note=[f'{100-tn:.1f}% are men and women who aren’t trans and {tn:.1f}% are trans or non-binary. Worked out as group size times the share of the group in these jobs.'])+8
cap(y,'ADJUSTED','Not a head count. How many in every 100 workers of that group have a science or tech job. Evened out for age.')
y=groups(y+24,S,N1,C,'% of group in natural and applied science jobs',['Non-binary means people who wrote in a gender that isn’t only man or only woman. It does not mean people who skipped the question:','blank or unclear gender answers (3.9%) were filled in by estimation, not counted as non-binary.'])+10
# New Zealand, Stats NZ 2025, table 4.05: natural and physical sciences + information technology + engineering
Z={'Trans and non-binary':round(10.7+6.4+7.1,1),'Not LGBTIQ+':round(8.2+4.1+9.5,1)};N2='New Zealand: science graduates'
title(y,N2,['New Zealand only. 2023 census. Bachelor’s','degree or higher in science, IT or engineering']);y+=14
cap(y,'ACTUAL','No bar. The New Zealand report gives percentages only, not the number of graduates.');y+=30
for g in NO:row(S,N2,'actual',g,'','not published','graduates')
cap(y,'ADJUSTED','Not a head count. How many in every 100 graduates of that group took these subjects. Not evened out for age.')
y=groups(y+24,S,N2,Z,'% of graduates with a science, IT or engineering degree',['For trade and diploma qualifications it is the other way round: 22.6% against 27.1%. This is what people studied, not their job.','Trans and non-binary means people whose stated gender differs from their sex recorded at birth, including anyone who gave another gender.','People who left gender blank are not in it.'])+10
# ---- sexuality
S='Sexuality';allS=set(W);ba=base(allS);ca=collections.Counter(G[i] for i in allS);cs=collections.Counter(G[i] for i in sci);bs=base(sci)
y=sec(y+18,S,'Weak data: small numbers, and many gay and bisexual people had to hide it.',ORD)
y=one(y,S,'For comparison: population',['Gay and bisexual: survey of 30 countries.','Never married: United States only'],ORD,ba,'Estimated share of adults. No head count exists for all these groups.','% of adults',['Gay men 4% of men, lesbians 1% of women, bisexual 4% of each (Ipsos). Never married by middle age: '+f"{2*ba[ORD[6]]:.1f}% of men, {2*ba[ORD[7]]:.1f}% of women, from US",'census figures matched to when each winner turned 50. Straight is everyone left over.'])
kn=sum(ca[k] for k in ORD);un=len(allS)-kn
def les(n,p):
  b=dict(ba);b['Lesbian']=p/2;c=dict(ca);c['Lesbian']=n;return sc({k:c.get(k,0)/b[k] for k in ORD})['Lesbian']
WN={k:ca[k] for k in ORD};SN={k:cs[k] for k in ORD};ks=sum(SN.values())
y=pair(y,S,'Nobel winners, 1901–2025',[f'World. All six prizes, {kn} winners'],ORD,WN,ba,f(WN,'Winners: '),'winners',True,
[f'Another {un} winners ({ca["Unknown, men"]} men, {ca["Unknown, women"]} women) are unknown, because no source checked mentions a marriage, partner or family. They are left out.'],
[f'The lesbian bar is only {ca["Lesbian"]} winners. The survey rounds lesbians to 1% of women: at 0.5% the bar would be {les(5,.5):.0f}%, at 1.5% it would be {les(5,1.5):.0f}%.',f'Counting only winners who said it publicly leaves 2 gay men, 2 lesbians and 1 bisexual man, and the lesbian bar falls to {les(2,1):.0f}%.'])
y=pair(y,S,'Nobel science winners, 1901–2025',[f'World. Physics, chemistry, medicine,',f'{ks} winners'],ORD,SN,bs,f(SN,'Winners: '),'winners',True,[f'Another {len(sci)-ks} science winners are unknown.'],['The gay, lesbian and bisexual bars are one person each.'])
# United States, NHIS 2013-2018 (Sansone and Carpenter 2020, table 2): people surveyed, and % of them in STEM jobs
U={'Straight, men':(59732,8.8),'Straight, women':(67367,3.0),'Gay man':(1524,6.5),'Lesbian':(1213,3.4),'Bisexual man':(426,7.7),'Bisexual woman':(1113,3.7)}
N={k:b for k,(a,b) in U.items()};UN={k:round(a*b/100) for k,(a,b) in U.items()};N3='United States: STEM workers'
title(y,N3,['United States only. Health survey,','2013–2018, about 131,000 people']);y+=14
cap(y,'ACTUAL',f(UN,'People in the survey, about: '))
y=full(y+24,S,N3,'actual',ORD[:6],sc(UN),UN,'estimated people in the survey sample with STEM jobs',note=['Survey respondents, not all US workers. The source gives group sizes and rates, so these counts are worked out from the two and are approximate.'])+8
cap(y,'ADJUSTED','Not a head count. How many in every 100 people of that group work in STEM.')
y=groups(y+24,S,N3,N,'% of group in STEM jobs',['Only the gap between gay and straight men is clearly larger than chance. The survey did not ask about being asexual or never having a partner.'])+10
ln(y);y+=34;tx(40,y,20,'What it shows',font_weight=700,fill=INK);tx(820,y,20,'What it doesn’t show',font_weight=700,fill=INK);y+=26
s16=AW['2016','sci','female'];t16=s16+AW['2016','sci','male']
KM=sum(ca[k] for k in ORD[::2]);KW=sum(ca[k] for k in ORD[1::2])
A_=[f'Men win far more Nobel Prizes per person. Women won {s16} of {t16} science prizes in 2016–2025,',
f"but that is up from {AW['1901','sci','female']-s16} of {AW['1901','sci','female']+AW['1901','sci','male']-t16} in 1901–2015.",
'Women are 41% of researchers but only 24% of the most-cited and 18% of inventors.',
'In the US, gay men are less likely than straight men to work in STEM. Lesbian and bisexual',
'women are about level with straight women.',
f'Men who never married and had no known partner are rarer among winners than expected:',
f'{ca[ORD[6]]} men, or {100*ca[ORD[6]]/KM:.1f}% of men with known records, against {2*ba[ORD[6]]:.1f}% in the population. Women are about',
f'level: {ca[ORD[7]]}, or {100*ca[ORD[7]]/KW:.1f}% against {2*ba[ORD[7]]:.1f}%. The {un} unknowns could change both.']
B_=['It can’t show that gender or sexuality changes how people think or how ideas flow. That idea is','possible, but these counts don’t test it.',
'Other explanations fit too: women were kept out of universities and labs for much of this period,','and being gay was a crime in many winners’ countries, so many would have hidden it.',
'A marriage or children doesn’t prove someone was straight, so the straight count is too high and','the gay and bisexual counts are too low. Nobody knows by how much.',
'“Asexual by action” describes what someone did, not how they felt.']
for i,l in enumerate(A_):tx(40,y+i*19,13,l,fill=INK)
for i,l in enumerate(B_):tx(820,y+i*19,13,l,fill=INK)
y+=8*19+18
NT=['Method: actual is the plain count or share. Adjusted divides each group’s number by its share of the population, then scales the results to add up to 100%. For Canada, New Zealand and the United States, adjusted is the percentage within each group instead. Printed shares are rounded to one decimal so that they total exactly 100. Prizes are counted in the gender section (someone who won twice counts twice), people in the sexuality section. Organizations and 2026 prizes are left out.',
'Straight: a marriage, partner or family with someone of a different sex, with nothing else documented. Taken from Wikidata and English Wikipedia, partly by automatic text search, so a few may be wrong.',
'Gay, lesbian, bisexual: counted only if the person said so, or if published letters, diaries or biographies document it. Rumors are left out. The 12 are Selma Lagerlöf, Jane Addams, Gabriela Mistral, Maria Ressa, Carolyn Bertozzi (lesbian); André Gide, Patrick White, Otto Warburg, Jacinto Benavente (gay); Svante Pääbo, Vicente Aleixandre, Thomas Mann (bisexual). Labels for people who never used one are historians’ readings. Mistral’s partner denied the relationship was romantic, and some biographers call Mann gay.',
'Asexual by action: biographies say the person never married, and no partner is recorded. This includes people under religious vows. It is a count of behavior, not orientation, and it does not say how anyone felt. Only winners who have died are counted. Their names, with a source for each, are in the data files. Its comparison is never-married people aged 45–54, which includes some who had partners, so the group is probably slightly undercounted here.',
'Population: the Ipsos survey (22,514 adults, 2023) was online, covers 30 mostly richer countries, and includes young people, who are more likely to say they are gay or bisexual than past generations were. The never-married figures are for US-born white people, 1850–1999 (Fitch and Ruggles), as the closest long record for mostly Western winners. For women worldwide it was 4.3% around 2010 (UN Women), which would make the never-married bars taller.',
'Canada: the make-up of the workforce covers employees aged 18–64 who are not students or self-employed, from a census study (Research Square, rs-8080057) that is an early version of a published paper. The rates by group are Statistics Canada’s, for ages 18 and over and evened out for age, so the two bars don’t match exactly. Definitions follow Statistics Canada’s 2021 guide to gender and sex at birth.',
'Other countries: New Zealand (Stats NZ) publishes jobs only in eight broad groups with no science or tech group, so degree subject is shown instead. The census of England and Wales has the same limit, lumps all trans people together, and its gender identity figures were downgraded in 2024. No usable figures were found for the United States or Australia.',
'STEM: researchers (Elsevier 2024), most-cited scientists (Ioannidis and others 2023), inventors (WIPO), Canadian jobs (Statistics Canada), New Zealand degrees (Stats NZ), US jobs by sexuality (Sansone and Carpenter 2020). Jobs show who works in STEM, not how much each person produces. No reliable count of discoveries by sexuality was found.']
for l in NT:
  cur=''
  for q in l.split():
    if len(cur)+len(q)>232:tx(40,y,11.5,cur,fill=MUT);y+=15.5;cur=''
    cur+=(' ' if cur else '')+q
  tx(40,y,11.5,cur,fill=MUT);y+=19
tx(1560,y+8,13,'Sources: Nobel Prize Outreach, Wikidata, Wikipedia, Ipsos, Elsevier, PLOS, WIPO, Statistics Canada, Stats NZ, Fitch & Ruggles',text_anchor='end',font_weight=600,fill=INK);H=int(y+30)
open(OUT+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="{H}" viewBox="0 0 1600 {H}" font-family="Inter, Helvetica, Arial, sans-serif"><title>{T1}</title><rect width="1600" height="{H}" fill="{BG}"/>'+'\n'.join(o)+'</svg>')
w=csv.writer(open(OUT+'-data.csv','w',newline=''));w.writerow(['section','measure','version','group','share_of_bar_pct','number','unit']);w.writerows(CSVR)
w=csv.writer(open(OUT+'-documented-winners.csv','w',newline=''));w.writerow(['winner','counted_as','evidence','strength','source'])
w.writerows(DOC)
print(H,un)
