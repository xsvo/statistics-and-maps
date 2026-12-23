tx(40,y,20,'What it shows',font_weight=700,fill=INK);tx(700,y,20,'The countries with the highest rates',font_weight=700,fill=INK);y+=25
nm={r['c']:r['n'] for r in rows};mm=lambda g:m(P[g],'tot');by={r['c']:r for r in rows}
if MODE==1:
  A=[f'Other authoritarian countries have the highest rate at home ({mm("Other authoritarian"):.1f}), twice the',f'Muslim-majority average ({mm("Muslim-majority"):.1f}). Communist countries follow at {mm("Communist"):.1f}, and democracies',f'are at {mm("Democracy"):.2f}.',
  f'The top spot depends on one estimate: the Central African Republic is {100*by["CAF"]["tot"]/sum(r["tot"] for r in P["Other authoritarian"]):.0f}% of that average,','mostly deaths from disease as the state collapsed. Counting only its other deaths,','the two groups would be about level (%.1f and %.1f).'%((sum(r['tot'] for r in P['Other authoritarian'])-by['CAF']['ew']['famine'][1])/37,mm('Muslim-majority')),
  'Among religions, Muslim-majority countries come first and Christian ones second.',
  'Palestine, Ukraine and Israel drop sharply here, because nearly all','deaths on their soil were caused by another side. They are in the other chart.']
else:
  A=['Israel has the highest rate by far, and is 99% of the democracy average. Most of','its number is from Gaza, then Lebanon.',
  f'In total deaths, Russia is first ({round(by["RUS"]["n0"]):,}), nearly all in Ukraine and Syria.','Its rate is lower because its population is about 17 times Israel’s.',
  f'Saudi Arabia’s {by["SAU"]["tot"]:.0f} is mostly an estimate: half of Yemen’s war famine, a split made',f'for this chart. Counting only its air strikes and border killings, it would be {(by["SAU"]["w"]["battle"][1]+by["SAU"]["w"]["civ"][1])*1e4/by["SAU"]["p2"]:.1f}.',f'That decides whether Muslim-majority ({mm("Muslim-majority"):.2f}) or democracy ({mm("Democracy"):.2f}) is first.',
  'Most countries, 161 of 200, have no deaths abroad on record.']
  k=sum(r['tot']==0 for r in rows);A[-1]=f'Most countries, {k} of 200, have no deaths abroad on record.'
T=[r for r in sorted(rows,key=lambda r:-r['tot'])][:14 if MODE==1 else 12]
tx(700,y,11.5,'Country',fill=MUT);tx(1010,y,11.5,'Rate',text_anchor='end',fill=MUT);tx(1110,y,11.5,'Deaths',text_anchor='end',fill=MUT);tx(1130,y,11.5,'Mostly from',fill=MUT)
for i,l in enumerate(A):tx(40,y+i*19,13,l,fill=INK)
for i,r in enumerate(T):
  yy=y+19+i*19;W_=r['wk'];z=[q for q in LL if q[0]==r['c'] and q[4]>0]
  if MODE==1:
    q=z[0];d={'conflict':'Wars and armed groups at home'}.get(q[2],{'CAF':'Hunger and disease as the state collapsed, 2020–23','SSD':'War hunger and disease','ETH':'Tigray famine, 2021–22 (disputed by Ethiopia)','YEM':'War famine, 2016–21, half of the total','NGA':'War famine in the northeast, 2016–19'}.get(r['c'],q[7]))
  else:
    c={}
    for q in z:c[q[1]]=c.get(q[1],0)+q[4]
    d=', '.join(f'{nm.get(a,"boats at sea")} {round(b):,}' for a,b in sorted(c.items(),key=lambda q:-q[1])[:3])
  bx(700,yy-10,12,12,'url(#hHigh)' if W_ and r['q1']=='High' else 'url(#hModerate)' if W_ else CC[r['q1']][2]);tx(719,yy,13,r['n'],font_weight=700,fill=INK);tx(1010,yy,13,f(r['tot']),text_anchor='end',fill=INK);tx(1110,yy,13,f'{round(r["n0"]):,}',text_anchor='end',fill=INK);tx(1130,yy,12.5,d,fill=INK)
y+=(len(T)+1)*19+18
inv=round(sum(sum(v) for v in N.values()))
COM=['Rates: deaths over the ten years, per 100,000 people of the country responsible, per year. Weaker sources, with diagonal lines, are estimates, rights-group and media tallies, or totals divided for this chart; they are not counted one by one.',
f'Left out of both charts: {inv:,} soldiers and fighters killed on another country’s land, or while attacking it, of which 234,508 are Russian soldiers killed in Ukraine. Counting them would make a country defending itself look like an attacker.',
'Not separated, because no reliable count exists: deaths caused by France and the UK in Syria, Iraq and the Sahel, by the United Arab Emirates in Yemen, and by Eritrean troops in battle. Support for armed groups abroad is not counted either: UN experts say Rwanda directs the M23 rebels in Congo, and Russia backed fighters in eastern Ukraine before 2022. Those deaths stay in the country where they happened.']
PS='Political system: V-Dem yearly ratings, type held in most of the ten years; communist states listed by hand; democracy types follow Wikipedia’s lists. India counts as authoritarian because V-Dem has rated it an electoral autocracy since 2017. Religion: Pew 2020; denominations: Pew 2009 and 2010.'
if MODE==1:
  FOOT=['What counts: civil wars, fights between armed groups, killings of civilians, famine linked to war or state policy, deaths in camps and prisons, and executions, when the country’s own government or groups on its soil caused them. Attacks by stateless groups such as Islamic State count where they happened.',
  'Taken out: deaths caused by foreign governments. For Syria, Iraq, Afghanistan, Somalia and Yemen the event records do not name the foreign forces, so estimates of their strikes were subtracted: 31,067 in Syria, 6,206 in Yemen, 2,957 in Afghanistan, 1,731 in Iraq and 1,129 in Somalia. The real numbers may be higher.',
  'Yemen’s war famine (223,000) is split evenly between Yemen’s own side and Saudi Arabia, an assumption for this chart. Gaza’s famine counts for Israel. North Korea’s camp figure is 80,000–120,000 prisoners multiplied by a former guard’s report of 3–4% dying each year. Karabakh counts as fighting inside Azerbaijan.']+COM+[PS,
  'Political terror: Political Terror Scale 2026 (187 of 200 countries). Torture: V-Dem expert ratings, reversed so higher is worse (176 of 200). Displacement: UNHCR and IDMC. These show conditions in the country, whoever caused them.','This compares averages. It does not show that a political system or religion caused the deaths.']
  SRC='Sources: UCDP, Amnesty International, World Peace Foundation, UN, SOHR, ACLED, Airwars, V-Dem, UNHCR, IDMC & Pew'
else:
  FOOT=['What counts: people killed outside a country’s own borders by its government’s forces, including invited air campaigns and strikes on armed groups, soldiers and civilians alike. The chart records who caused the deaths, not who started the war or whether it was lawful. Ukraine’s number is from fighting and strikes inside Russia.',
  'Israel: Gaza and the West Bank count as Palestine. Its number includes 12,675 deaths from hunger and disease in Gaza (range 269–51,510). Palestine’s number is people killed in Israel by Hamas and allied groups, because Hamas governed Gaza.',
  'Estimates: Russia in Syria and the US-led coalition in Syria from the Syrian Observatory for Human Rights; coalition in Iraq from Airwars, civilians only; US in Afghanistan from the Bureau of Investigative Journalism; US in Somalia from New America; Saudi-led coalition in Yemen from ACLED, civilians only; Turkey in Syria from the Syrian Observatory, including allied militias. Whole coalitions are counted for the leading country.']+COM+[PS,'This compares averages. It does not show that a political system or religion caused the deaths.']
  SRC='Sources: UCDP, SOHR, Airwars, Bureau of Investigative Journalism, New America, ACLED, HRW, World Peace Foundation, UN, V-Dem & Pew'
