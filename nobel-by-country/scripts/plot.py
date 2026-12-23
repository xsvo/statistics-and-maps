import sys;sys.path.insert(0,'.')
from hist import *
OUT=sys.argv[1];W_=1600;INK='#15191E';MUT='#5A636D';BG='#F7F9FA'
esc=lambda s:str(s).replace('&','&amp;').replace('<','&lt;');o=[]
def tx(x,y,s,t,**a):o.append(f'<text x="{x:g}" y="{y:g}" font-size="{s}" '+' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())+f'>{esc(t)}</text>')
def ln(y):o.append(f'<line x1="40" y1="{y}" x2="1560" y2="{y}" stroke="#CBD3DA"/>')
def bx(x,y,w,h,c,t=''):o.append(f'<rect x="{x:.2f}" y="{y:g}" width="{max(w,.6):.2f}" height="{h}" fill="{c}">'+(f'<title>{esc(t)}</title>' if t else '')+'</rect>')
COL={'Democracy':'#257de0','Communist':'#ec4647','Monarchy':'#f2a600','Muslim-majority':'#008a17','Other authoritarian':'#ee7fac','Fascist':'#6a4ce2',
'Christian':'#257de0','Jewish':'#00b894','Unaffiliated':'#f2a600','Buddhist':'#6a4ce2','Hindu':'#ee7fac','Muslim':'#008a17','Other':'#5F6B7A'}
WH={'#5F6B7A','#257de0','#008a17','#6a4ce2'}
LB={'Monarchy':'Ruling monarchy','Unaffiliated':'No religion','Other':'Folk religions'}
PO=['Democracy','Communist','Monarchy','Muslim-majority','Other authoritarian','Fascist'];RO=['Christian','Jewish','Unaffiliated','Buddhist','Muslim','Hindu','Other']
o.append('<defs>'+''.join(f'<pattern id="h{c[1:]}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="{c}"/><rect width="2" height="7" fill="#FFFFFF"/></pattern>' for c in set(COL.values()))+'</defs>')
X0,BW=430,1130;CSVR=[]
def bar(y,name,sub,order,sh,note,hatch=(),raw=None,sec='',unit=''):
  ln(y);tx(40,y+29,16,name,font_weight=700,fill=INK)
  for i,l in enumerate(sub):tx(40,y+48+i*16,12.5,l,fill=MUT)
  x=X0
  for g in order:
    v=sh.get(g) or 0
    if raw is not None:CSVR.append([sec,name+' '+' '.join(sub),LB.get(g,g),'' if g not in sh else round(v,2),*raw.get(g,('','','')),unit])
    if v<=0:continue
    w=v/100*BW;c=COL[g];h=g in hatch or hatch=='all'
    bx(x,y+14,w-(2 if w>4 else 0),36,f'url(#h{c[1:]})' if h else c,f'{LB.get(g,g)}: {v:.1f}%')
    s=(f'{v:.1f}%' if 99<v<100 else f'{v:.0f}%') if v>=1.5 else ''
    if w>=34 and s:
      if h:bx(x+w/2-20,y+22,38,20,c)
      tx(round(x+w/2-1,1),y+37,14,s,text_anchor='middle',font_weight=700,fill='#FFFFFF' if c in WH else INK)
    x+=w
  for i,l in enumerate(note):tx(X0,y+68+i*16,12.5,l,fill=MUT)
  return y+62+16*max(len(note),len(sub)-1)+8
def sec(y,t,d,order,lab):
  ln(y);bx(40,y+1,1520,36,'#E9EEF2');tx(52,y+25,18,t,font_weight=700,fill=INK);tx(52+len(t)*9.8+16,y+25,13.5,d,fill=MUT)
  x=X0;y+=46
  for g in order:
    s=lab.get(g,LB.get(g,g));bx(x,y,13,13,COL[g]);tx(x+18,y+11.5,13,s,fill=INK,font_weight=600);x+=len(s)*7.4+42
  return y+24
f3=lambda v:'0' if v==0 else f'{v:,.0f}' if v>=10 else f'{v:.1f}' if v>=1 else f'{v:.2f}' if v>=.01 else 'under 0.01'
def note(m,order,k,pre):
  return [pre+' · '.join(f'{LB.get(g,g)} '+(f3(m[g][2]*k) if g in m and m[g][2] is not None else 'no data') for g in order if g in m)]
def sh2(m):
  s=sum(v[2] or 0 for v in m.values());return {g:100*v[2]/s for g,v in m.items() if v[2] is not None}
cnt=lambda m,order:'Winners: '+' · '.join(f'{LB.get(g,g)} {m[g][0]:g}' for g in order if g in m)
bx(40,0,56,7,'#E0000C');tx(40,52,32,'Nobel Prizes and Useful Science, by Political System and Religion',font_weight=700,fill=INK,letter_spacing='-0.5')
tx(40,82,18,'Bars add up to 100% and are worked out per person, as if every group had the same number of people. 2016–2025 unless marked.',fill=MUT)
tx(40,108,14,'How to read it: 80% means that if all the groups were the same size, that group would produce 80 of every 100 prizes, top studies or dollars earned.',fill=INK)
bx(40,121,30,13,'url(#h257de0)');tx(78,132,13,'Diagonal lines: weaker measure, or too few winners to trust',fill=INK)
RI,RG=rates('i'),rates('g')
def raw(m,k):return {g:(round(v[0],2),f'{v[1]:.6g}',None if v[2] is None else f'{v[2]*k:.4g}') for g,v in m.items()}
GN={'Liberal and electoral democracy':'Democracy','Other military or authoritarian':'Other authoritarian','Communist':'Communist','Muslim-majority countries':'Muslim-majority','Ruling monarchy':'Monarchy','Fascist and Nazi':'Fascist'}
HG={GN[k]:v for k,v in oe_gov().items()};HR=oe_today('g',lambda n:n['sci'],'w')
def popbar(y,key,order,sname):
  T=collections.Counter()
  for r in R:T[r[key]]+=r['p']
  s=sum(T.values());return bar(y,'For comparison: population',['Actual share of the world’s people, 2020'],[g for g in order if g in T],{g:100*v/s for g,v in T.items()},[' · '.join(f'{LB.get(g,g)} {T[g]/1e6:,.0f} million' if T[g]>=1e7 else f'{LB.get(g,g)} {T[g]/1e6:.1f} million' for g in order if g in T)],raw={g:(round(v),'','') for g,v in T.items()},sec=sname,unit='people')
def block(y,RT,order,H,hs,hn,hatchH,sname):
  A=RT['nob_all_born'];B=RT['nob_sci_work'];k9=1e9/1
  y=bar(y,'Nobel Prizes, all six',['By country of birth'],order,sh2(A),[cnt(A,order)],raw=raw(A,1e8*10),sec=sname,unit='per 100m people over ten years')
  y=bar(y,'Nobel science prizes',['By country where the winner worked'],order,sh2(B),[cnt(B,order)],raw=raw(B,1e9),sec=sname,unit='per 100m people over ten years')
  y=bar(y,'Nobel science prizes, 1901–2025',hs,order,sh2(H),[cnt(H,order)]+hn,hatch=hatchH,raw={g:(round(v[0],2),round(v[1],2),round(v[2],3)) for g,v in H.items()},sec=sname,unit='winners divided by winners expected from share of world population')
  t=RT['pap_top1'];y=bar(y,'Research others build on most',['STEM and medical studies in the top 1% for citations'],order,sh2(t),note(t,order,1e6,'Studies a year per million people: ') ,raw=raw(t,1e6),sec=sname,unit='per million people a year')
  t=RT['royalties'];y=bar(y,'Money earned from inventions',['Fees other countries pay to use patents,','designs and brands'],order,sh2(t),note(t,order,1,'US dollars a year per person: '),raw=raw(t,1),sec=sname,unit='US$ per person a year')
  t=RT['patents'];y=bar(y,'Patents applied for at home',['Weaker: counts applications, not whether','they were granted or used'],order,sh2(t),note(t,order,1e6,'Applications a year per million people: '),hatch='all',raw=raw(t,1e6),sec=sname,unit='per million people a year')
  return y
y=sec(150,'By political system','Muslim-majority countries are their own group and are taken out of the others.',PO,{'Monarchy':'Ruling monarchy (Eswatini)','Fascist':'Fascist (1901–1945 only)'})
y=popbar(y,'i',PO,'Political system')
fw=sum(1 for n in N if n['sci'] and 1901<=n['y']<=1932 for w in n['w'] if w=='DEU')
y=block(y,RI,PO,HG,['By government in charge that year'],[f'Fascist is only 8 winners, in Germany and Italy. Germany already had {fw} before the Nazis took power, so this doesn’t show that fascism helped science.','Ruling monarchy in this row is mostly Germany before 1919, not Eswatini.'],('Fascist','Monarchy'),'Political system')
y=sec(y+18,'By largest religion of the country','The same countries sorted again. This is the country’s religion, not the winner’s own.',RO,{'Jewish':'Jewish (Israel only)','Other':'Folk religions (Taiwan only)'})
y=popbar(y,'g',RO,'Largest religion')
y=block(y,RG,RO,HR,['By country’s largest religion today'],['Israel’s share comes from 4 winners in a country of about 9 million people, so it is less certain than Christian countries’ 624.'],('Jewish',),'Largest religion')
y=sec(y+18,'By the winner’s own religion or family background','All Nobel Prizes, 1901–2000. Counts people, not countries.',RO,{'Other':'Other religions'})
LB['Other']='Other religions'
SV={'Christian':65.4,'Jewish':100*138/654,'Unaffiliated':10.5,'Buddhist':100*7/654,'Hindu':100*3/654,'Muslim':100*5/654};SV['Other']=100-sum(SV.values())
PW={'Christian':28.8,'Jewish':.2,'Unaffiliated':24.2,'Buddhist':4.1,'Hindu':14.9,'Muslim':25.6,'Other':2.2}
pl=lambda d:[' · '.join(f'{LB.get(g,g)} {d[g]:.1f}%' for g in RO)]
rr=lambda d:{g:('','','') for g in d}
y=bar(y,'World population',['Actual share, 2020'],RO,PW,pl(PW),raw=rr(PW),sec='Own religion',unit='% of people')
y=bar(y,'Nobel winners',['Actual share of the 654 winners'],RO,SV,pl(SV),raw=rr(SV),sec='Own religion',unit='% of winners')
q={g:SV[g]/PW[g] for g in RO};s=sum(q.values());Q={g:100*v/s for g,v in q.items()}
y=bar(y,'Nobel winners per person',['Same scale as the bars above'],RO,Q,['Jewish winners include people with Jewish family who may not have been religious. The Jewish share of the world was larger before the Holocaust, so this bar is too high,','but Jewish winners are far above their population share on any reasonable figure.'],hatch='all',raw=rr(Q),sec='Own religion',unit='% after dividing by population share')
ln(y);y+=34;tx(40,y,20,'What it shows',font_weight=700,fill=INK);tx(820,y,20,'What it doesn’t show',font_weight=700,fill=INK);y+=26
si,sg=sh2(RI['pap_top1']),sh2(RG['pap_top1']);mb=[n for n in N if n['y']>=2016 and n['sci'] and n['b'] and C[n['b']]['g']=='Muslim'];assert len(mb)==3
us=sum(n['w'].count('USA')/len(n['w']) for n in N if n['sci'] and n['y']>=2016);tot=sum(n['sci'] for n in N if n['y']>=2016)
A=[f'Democracies lead on every 2016–2025 measure except patents: {sh2(RI["nob_sci_work"])["Democracy"]:.1f}% of science prizes, {si["Democracy"]:.0f}% of',f'top research and {sh2(RI["royalties"])["Democracy"]:.0f}% of invention income, per person.',
'Communist countries lead only on patents, almost all from China. They are second on top research.',
'Three science winners were born in Muslim-majority countries (Jordan, Lebanon, Tunisia).','All three were working in the United States when they won.',
f'The United States alone hosted {us:g} of the {tot} science winners.']
Bt=['It doesn’t show that religion or politics caused the results. Money matters a lot: richer countries','produce far more top research per person (correlation 0.83 across 184 countries).',
'Israel, Taiwan and Eswatini are each a whole group on their own. Israel beats the Christian average','on top research, but Switzerland (213 studies a year per million people), Denmark (177) and','Singapore (149) all beat Israel (61).',
'Nobel Prizes often reward work done decades earlier, sometimes in another country.']

for i,l in enumerate(A):tx(40,y+i*19,13,l,fill=INK)
for i,l in enumerate(Bt):tx(820,y+i*19,13,l,fill=INK)
y+=6*19+18
NT=['Method: each group’s total is divided by its population, then the results are scaled to add up to 100%. The 1901–2025 rows compare each group’s winners with the number expected from its share of the world’s people in each award year, because the world had far fewer people in 1901. Prizes split between countries are divided equally. Birthplaces follow today’s borders.',
'Nobel: official Nobel Prize records, 995 awards to people and 31 to organizations up to 2025 (organizations are left out). 2026 prizes are left out to match the other charts. Seven and a half science prizes won in colonies, occupied countries or years with no rated government (such as Germany and Japan just after 1945) are not in the political 1901–2025 row.',
'Useful science: no source measures usefulness directly, so three stand-ins are used. Top 1% research (OpenAlex) is what other scientists build on most; a study with authors in several countries counts once for each, which favors small countries. Invention income (World Bank) includes brands as well as patents, and is inflated in tax havens such as Ireland, Luxembourg and the Netherlands. Patent applications (World Bank, WIPO) are swollen by subsidies in China.',
'Missing data: Taiwan has no World Bank patent or income data, so it is absent from those bars. Countries with no data are left out of both sides of the sum, including North Korea, Iran and Nigeria for income and several poor African countries for patents. That slightly flatters their groups.',
'Groups are the same as in the earlier charts: political type held in most of 2016–2025 (V-Dem), largest religion in 2020 (Pew). India and Hungary count as other authoritarian. The Netherlands and Japan count as no religion. Lebanon counts as Muslim-majority. Government by year since 1901 follows the earlier 1900–2025 chart.',
'Winners’ own religion: Baruch Shalev, 100 Years of Nobel Prizes (2003), quoted from secondary summaries, not checked in the book. “No religion” means atheists, agnostics and freethinkers. World shares: Pew, 2020.']
for l in NT:
  cur=''
  for q_ in l.split():
    if len(cur)+len(q_)>235:tx(40,y,11.5,cur,fill=MUT);y+=15.5;cur=''
    cur+=(' ' if cur else '')+q_
  tx(40,y,11.5,cur,fill=MUT);y+=19
tx(1560,y+8,13,'Sources: Nobel Prize Outreach, OpenAlex, World Bank, Our World in Data, V-Dem, Pew, Shalev',text_anchor='end',font_weight=600,fill=INK);H=int(y+30)
open(OUT+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H}" viewBox="0 0 {W_} {H}" font-family="Inter, Helvetica, Arial, sans-serif"><title>Nobel Prizes and useful science by political system and religion</title><rect width="{W_}" height="{H}" fill="{BG}"/>'+'\n'.join(o)+'</svg>')
w=csv.writer(open(OUT+'-data.csv','w',newline=''));w.writerow(['section','measure','group','share_of_bar_pct','total','base (person-years, people, or expected winners)','rate','rate_unit']);w.writerows(CSVR)
w=csv.writer(open(OUT+'-winners.csv','w',newline=''));w.writerow('year,winner,prize,born_in,worked_in,political_system_of_birth_country_2016_2025,largest_religion_of_birth_country,government_where_worked_that_year'.split(','))
for n in sorted(N,key=lambda n:(n['y'],n['cat'])):
  b=C.get(n['b']);w.writerow([n['y'],n['n'],n['cat'],n['b'] or 'organization','; '.join(n['w']),b['i'] if b else '',b['g'] if b else '','; '.join(gov(x,n['y']) or 'not rated' for x in n['w'])])
w=csv.writer(open(OUT+'-countries.csv','w',newline=''));w.writerow('country,code,political_system,largest_religion,population_2020,winners_born_2016_2025,science_winners_working_2016_2025,top_1pct_studies_2016_2025,invention_income_usd_a_year,home_patent_applications_a_year'.split(','))
for c,r in C.items():
  av=lambda X:round(sum(X[c].values())/len(X[c])) if X.get(c) else ''
  w.writerow([r['country'],c,r['i'],r['g'],round(r['p']),sum(n['b']==c for n in N if n['y']>=2016),round(sum(n['w'].count(c)/len(n['w']) for n in N if n['y']>=2016 and n['sci']),2),OA['top1'].get(i2[c],0),av(ROY),av(PAT)])
print(H,'personal',sum(not n['org'] for n in N),'org',sum(n['org'] for n in N),fw)
