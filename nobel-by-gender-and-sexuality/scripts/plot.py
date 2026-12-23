import sys,csv,math
sys.path.insert(0,'.')
from count import *
OUT=sys.argv[1];INK='#15191E';MUT='#5A636D';BG='#F7F9FA';o=[];CSVR=[]
esc=lambda s:str(s).replace('&','&amp;').replace('<','&lt;')
def tx(x,y,s,t,**a):o.append(f'<text x="{x:g}" y="{y:g}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
def ln(y):o.append(f'<line x1="40" y1="{y}" x2="1560" y2="{y}" stroke="#CBD3DA"/>')
def bx(x,y,w,h,c,t=''):o.append(f'<rect x="{x:.2f}" y="{y:g}" width="{max(w,.6):.2f}" height="{h}" fill="{c}">'+(f'<title>{esc(t)}</title>' if t else '')+'</rect>')
COL={'Men':'#0f7c8a','Women':'#ee7fac','Trans men':'#f2a600','Trans women':'#6a4ce2','Non-binary':'#5F6B7A',
'Straight, men':'#257de0','Straight, women':'#86b6f4','Gay man':'#008a17','Lesbian':'#5fbe72','Bisexual man':'#6a4ce2','Bisexual woman':'#a897f2','Asexual by action, men':'#c97a00','Asexual by action, women':'#f7c548'}
WH={'#0f7c8a','#257de0','#008a17','#6a4ce2','#5F6B7A'}
LB={'Straight, men':'Straight men','Straight, women':'Straight women','Gay man':'Gay men','Lesbian':'Lesbian women','Bisexual man':'Bisexual men','Bisexual woman':'Bisexual women','Asexual by action, men':'Asexual by action, men','Asexual by action, women':'Asexual by action, women'}
lb=lambda g:LB.get(g,g)
o.append('<defs>'+''.join(f'<pattern id="h{c[1:]}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="{c}"/><rect width="2" height="7" fill="#FFFFFF"/></pattern>' for c in set(COL.values()))+'</defs>')
X0,BW=430,1130
def bar(y,sec_,name,sub,order,sh,note,hatch=False,tot=None,unit=''):
  ln(y);tx(40,y+29,16,name,font_weight=700,fill=INK)
  for i,l in enumerate(sub):tx(40,y+48+i*16,12.5,l,fill=MUT)
  x=X0
  for g in order:
    v=sh.get(g,0);CSVR.append([sec_,name,lb(g),round(v,2),(tot or {}).get(g,''),unit])
    if v<=0:continue
    w=v/100*BW;c=COL[g];bx(x,y+14,w-(2 if w>4 else 0),36,f'url(#h{c[1:]})' if hatch else c,f'{lb(g)}: {v:.1f}%')
    if w>=(42 if hatch else 34):
      s=f'{v:.0f}%'
      if hatch:bx(x+w/2-20,y+22,38,20,c)
      tx(round(x+w/2-1,1),y+37,14,s,text_anchor='middle',font_weight=700,fill='#FFFFFF' if c in WH else INK)
    x+=w
  for i,l in enumerate(note):tx(X0,y+68+i*16,12.5,l,fill=MUT)
  return y+62+16*max(len(note),len(sub)-1)+8
def sec(y,t,d,order):
  ln(y);bx(40,y+1,1520,36,'#E9EEF2');tx(52,y+25,18,t,font_weight=700,fill=INK);tx(52+len(t)*10.4+22,y+25,13.5,d,fill=MUT)
  x=X0;y+=46
  for g in order:
    s=lb(g)
    if x+len(s)*7.4+20>1565:x=X0;y+=22
    bx(x,y,13,13,COL[g]);tx(x+18,y+11.5,13,s,fill=INK,font_weight=600);x+=len(s)*7.4+42
  return y+24
sc=lambda r:{k:100*v/sum(r.values()) for k,v in r.items()}
f=lambda d,p='':p+' · '.join(f'{lb(k)} {v}' for k,v in d.items())
T1='Nobel Prizes and STEM Output, by Gender and Sexuality'
bx(40,0,56,7,'#E0000C');tx(40,52,32,T1,font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,82,18,'Bars add up to 100% and are worked out per person, as if every group had the same number of people.',fill=MUT)
tx(40,108,14,'How to read it: 80% means that if all the groups were the same size, that group would produce 80 of every 100 winners, studies or workers.',fill=INK)
bx(40,121,30,13,'url(#h257de0)');tx(78,132,13,'Diagonal lines: too few winners to trust, or winners whose sexuality was hidden and is undercounted',fill=INK)
# ---- gender
GO=['Men','Women'];P={'Men':50.3,'Women':49.7}
y=sec(150,'Men and women','Strong data: the Nobel Prize records everyone’s gender.',GO)
S='Men and women'
y=bar(y,S,'For comparison: population',['Actual share of the world’s people'],GO,P,['Men 50.3% · Women 49.7%'],unit='% of people')
def nb(y,name,sub,k,extra=()):
  d={'Men':AW[k+('male',)],'Women':AW[k+('female',)]}
  return bar(y,S,name,sub,GO,sc({g:d[g]/P[g] for g in GO}),[f(d,'Prizes won: ')]+list(extra),tot=d,unit='prizes')
y=nb(y,'Nobel Prizes, all six',['2016–2025'],('2016','all'))
y=nb(y,'Nobel science prizes',['2016–2025. Physics, chemistry, medicine'],('2016','sci'))
pw=lambda c:f"{AW['1901',c,'female']} of {AW['1901',c,'female']+AW['1901',c,'male']}"
y=nb(y,'Nobel Prizes, all six',['1901–2025'],('1901','all'),[f"Women by prize: peace {pw('Peace')} · literature {pw('Literature')} · medicine {pw('Physiology or Medicine')} · chemistry {pw('Chemistry')} · economics {pw('Economic Sciences')} · physics {pw('Physics')}"])
def st(y,n,sub,w,note):return bar(y,S,n,sub,GO,sc({'Men':(100-w)/P['Men'],'Women':w/P['Women']}),note,tot={'Men':round(100-w,1),'Women':w},unit='actual % share')
y=st(y,'Active researchers',['Worldwide, all fields, 2022'],41,['Actual share: Men 59% · Women 41%. In physical sciences women are 33%. In 2001 women were 28% of all researchers.'])
tw=round(100*31725/(31725+101918),1)
y=st(y,'Most-cited scientists',['Top 2% for citations in a single recent year'],tw,[f'Scientists: Men 101,918 · Women 31,725. Another 61,672 had names that could not be sorted and are left out.'])
y=st(y,'Inventors on world patents',['International applications, 2024'],18,['Actual share: Men 82% · Women 18%. In 2014 women were 12%.'])
# ---- trans
TO=['Men','Women','Trans men','Trans women','Non-binary'];S='Trans and non-binary'
y=sec(y+18,S,'No Nobel winner up to 2025 is publicly known to be trans or non-binary, so there is no Nobel bar.',TO)
C={'Men':11.4,'Women':3.8,'Trans men':6.3,'Trans women':6.4,'Non-binary':10.6}
y=bar(y,S,'Working in science and tech jobs',['Canada, 2021 census, evened out for age.','Men and women here means not trans'],TO,sc(C),['Share of each group in these jobs: '+' · '.join(f'{k} {v}%' for k,v in C.items()),'Canada is used because its census counts trans and non-binary people directly. This is jobs, not prizes or discoveries.'],tot=C,unit='% of group in natural and applied science jobs')
# ---- sexuality
S='Sexuality';allS=set(W);ba=base(allS);ca=collections.Counter(G[i] for i in allS);cs=collections.Counter(G[i] for i in sci);bs=base(sci)
y=sec(y+18,S,'Weak data: small numbers, and many gay and bisexual people had to hide it.',ORD)
y=bar(y,S,'For comparison: population',['Estimated actual share of adults'],ORD,ba,['Gay men 4% of men, lesbians 1% of women, bisexual 4% of each (Ipsos, 30 countries). Never married by middle age: '+f"{2*ba[ORD[6]]:.1f}% of men, {2*ba[ORD[7]]:.1f}% of women,",'from US census figures matched to when each winner turned 50. Straight is everyone left over.'],unit='% of adults')
kn=sum(ca[k] for k in ORD);un=len(allS)-kn
y=bar(y,S,'Nobel winners, actual share',[f'All six prizes, 1901–2025. {kn} winners'],ORD,{k:100*ca[k]/kn for k in ORD},[f({k:ca[k] for k in ORD},'Winners: '),f'Another {un} winners ({ca["Unknown, men"]} men, {ca["Unknown, women"]} women) are unknown, because no source checked mentions a marriage, partner or family. They are left out.'],hatch=True,tot=ca,unit='winners')
ra=sc({k:ca[k]/ba[k] for k in ORD})
def les(n,p):
  b=dict(ba);b['Lesbian']=p/2;c=dict(ca);c['Lesbian']=n;return sc({k:c.get(k,0)/b[k] for k in ORD})['Lesbian']
y=bar(y,S,'Nobel winners per person',['Same winners, evened out for group size'],ORD,ra,[f'The lesbian bar is only {ca["Lesbian"]} winners. The survey rounds lesbians to 1% of women: at 0.5% the bar would be {les(5,.5):.0f}%, at 1.5% it would be {les(5,1.5):.0f}%.',f'Counting only winners who said it publicly leaves 2 gay men, 2 lesbians and 1 bisexual man, and the lesbian bar falls to {les(2,1):.0f}%.' ],hatch=True,tot={k:round(ca[k]/ba[k],3) for k in ORD},unit='winners per 1% of adults')
rs=sc({k:cs[k]/bs[k] for k in ORD});ks=sum(cs[k] for k in ORD)
y=bar(y,S,'Science winners per person',['Physics, chemistry, medicine, 1901–2025'],ORD,rs,[f({k:cs[k] for k in ORD},'Winners: '),f'The gay, lesbian and bisexual bars are one person each. {len(sci)-ks} more science winners are unknown.'],hatch=True,tot=cs,unit='winners')
N={'Straight, men':8.8,'Straight, women':3.0,'Gay man':6.5,'Lesbian':3.4,'Bisexual man':7.7,'Bisexual woman':3.7}
rn=sc(N)
y=bar(y,S,'Working in STEM jobs',['United States, 2013–2018 health survey,','about 131,000 people'],ORD[:6],rn,[f({k:f'{v}%' for k,v in N.items()},'Share of each group in STEM jobs: '),'Best sexuality data here, because people answered for themselves. Only the gap between gay and straight men is clearly larger than chance.','The survey did not ask about being asexual or never having a partner.'],tot=N,unit='% of group in STEM jobs')
ln(y);y+=34;tx(40,y,20,'What it shows',font_weight=700,fill=INK);tx(820,y,20,'What it doesn’t show',font_weight=700,fill=INK);y+=26
s16=AW['2016','sci','female'];t16=s16+AW['2016','sci','male']
KM=sum(ca[k] for k in ORD[::2]);KW=sum(ca[k] for k in ORD[1::2])
A_=[f'Men win far more Nobel Prizes per person. Women won {s16} of {t16} science prizes in 2016–2025,',
f"but that is up from {AW['1901','sci','female']-s16} of {AW['1901','sci','female']+AW['1901','sci','male']-t16} in 1901–2015.",
'Women are 41% of researchers but only 24% of the most-cited and 18% of inventors.',
'Gay men are less likely than straight men to work in STEM. Lesbian and bisexual women',
'are about level with straight women.',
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
NT=['Method: each group’s share of winners is divided by its share of the population, then the results are scaled to add up to 100%. Prizes are counted in the gender section (someone who won twice counts twice), people in the sexuality section. Organizations and 2026 prizes are left out.',
'Straight: a marriage, partner or family with someone of a different sex, with nothing else documented. Taken from Wikidata and English Wikipedia, partly by automatic text search, so a few may be wrong.',
'Gay, lesbian, bisexual: counted only if the person said so, or if published letters, diaries or biographies document it. Rumors are left out. The 12 are Selma Lagerlöf, Jane Addams, Gabriela Mistral, Maria Ressa, Carolyn Bertozzi (lesbian); André Gide, Patrick White, Otto Warburg, Jacinto Benavente (gay); Svante Pääbo, Vicente Aleixandre, Thomas Mann (bisexual). Labels for people who never used one are historians’ readings. Mistral’s partner denied the relationship was romantic, and some biographers call Mann gay.',
'Asexual by action: biographies say the person never married, and no partner is recorded. This includes people under religious vows. It is a count of behavior, not orientation, and it does not say how anyone felt. Only winners who have died are counted. Their names, with a source for each, are in the data files. Its comparison is never-married people aged 45–54, which includes some who had partners, so the group is probably slightly undercounted here.',
'Population: the Ipsos survey (22,514 adults, 2023) was online, covers 30 mostly richer countries, and includes young people, who are more likely to say they are gay or bisexual than past generations were. The never-married figures are for US-born white people, 1850–1999 (Fitch and Ruggles), as the closest long record for mostly Western winners. For women worldwide it was 4.3% around 2010 (UN Women), which would make the never-married bars taller.',
'STEM: researchers (Elsevier 2024), most-cited scientists (Ioannidis and others 2023), inventors (WIPO), Canadian jobs (Statistics Canada), US jobs by sexuality (Sansone and Carpenter 2020). Jobs show who works in STEM, not how much each person produces. No reliable count of discoveries by sexuality was found.']
for l in NT:
  cur=''
  for q in l.split():
    if len(cur)+len(q)>232:tx(40,y,11.5,cur,fill=MUT);y+=15.5;cur=''
    cur+=(' ' if cur else '')+q
  tx(40,y,11.5,cur,fill=MUT);y+=19
tx(1560,y+8,13,'Sources: Nobel Prize Outreach, Wikidata, Wikipedia, Ipsos, Elsevier, PLOS, WIPO, Statistics Canada, Fitch & Ruggles',text_anchor='end',font_weight=600,fill=INK);H=int(y+30)
open(OUT+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="{H}" viewBox="0 0 1600 {H}" font-family="Inter, Helvetica, Arial, sans-serif"><title>{T1}</title><rect width="1600" height="{H}" fill="{BG}"/>'+'\n'.join(o)+'</svg>')
w=csv.writer(open(OUT+'-data.csv','w',newline=''));w.writerow(['section','measure','group','share_of_bar_pct','underlying_number','underlying_unit']);w.writerows(CSVR)
w=csv.writer(open(OUT+'-documented-winners.csv','w',newline=''));w.writerow(['winner','counted_as','evidence','strength','source'])
w.writerows(DOC)
print(H,{k:round(v,1) for k,v in ra.items()},{k:round(v,1) for k,v in rs.items()},un)
