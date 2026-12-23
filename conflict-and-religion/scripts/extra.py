# deaths 2016-2025 added to the UCDP counts. (code, kind, low, best, high, solid, what, source, url)
import collections
from demo import cls2
AM={2016:'AFG 6 BGD 10 BLR 4 BWA 1 EGY 44 IDN 4 IRN 567 IRQ 88 JPN 3 MYS 9 NGA 3 PAK 87 PSE 3 SAU 154 SGP 4 SOM 14 SSD 2 SDN 2 TWN 1 USA 20',
2017:'AFG 5 BHR 3 BGD 6 BLR 2 EGY 35 IRN 507 IRQ 125 JPN 4 JOR 15 KWT 7 MYS 4 PAK 60 PSE 6 SAU 146 SGP 8 SOM 24 SSD 4 ARE 1 USA 23 YEM 2',
2018:'AFG 3 BLR 4 BWA 2 EGY 43 IRN 253 IRQ 52 JPN 15 PAK 14 SAU 149 SGP 13 SOM 13 SSD 7 SDN 2 TWN 1 THA 1 USA 25 YEM 4',
2019:'BHR 3 BGD 2 BLR 2 BWA 1 EGY 32 IRN 251 IRQ 100 JPN 3 PAK 14 SAU 184 SGP 4 SOM 12 SSD 11 SDN 1 SYR 2 USA 22 YEM 7',
2020:'BGD 2 BWA 3 EGY 107 IND 4 IRN 246 IRQ 45 OMN 4 QAT 1 SAU 27 SOM 11 SSD 2 SYR 2 TWN 1 USA 17 YEM 5',
2021:'BGD 5 BLR 1 BWA 3 EGY 83 IRN 314 IRQ 17 JPN 3 OMN 2 SAU 65 SOM 21 SSD 9 SYR 24 ARE 1 USA 11 YEM 14',
2022:'IRN 576 SAU 196 EGY 24 USA 18 IRQ 11 SGP 11 KWT 7 SOM 6 SSD 5 PSE 5 YEM 4 BGD 4 MMR 4 BLR 1 JPN 1 AFG 2 SYR 2',
2023:'IRN 853 SAU 172 SOM 38 USA 24 IRQ 16 YEM 15 EGY 8 BGD 5 KWT 5 SGP 5 AFG 2 PSE 2 SYR 2',
2024:'AFG 2 EGY 13 IRN 972 IRQ 63 KWT 6 OMN 3 SAU 345 SGP 9 SOM 34 SYR 2 USA 25 YEM 38',
2025:'AFG 6 EGY 23 IRN 2159 IRQ 2 JPN 1 KWT 17 SAU 356 SGP 17 SOM 17 SSD 1 TWN 1 ARE 3 USA 47 YEM 51'}
TOT={2016:1032,2017:993,2018:690,2019:657,2020:483,2021:579,2022:883,2023:1153,2024:1518,2025:2707}
ex=collections.Counter();chk={}
for y,s in AM.items():
  t=s.split();v=dict(zip(t[::2],map(int,t[1::2])));ex.update(v);chk[y]=TOT[y]-sum(v.values())
W='https://pmc.ncbi.nlm.nih.gov/articles/PMC11603759/';DW='de Waal 2025, Disasters, table of great famines'
X=[('YEM','famine',67000,223000,223000,0,'War famine 2016-21','UNDP via '+DW+'; low Save the Children',W),
('ETH','famine',29000,336000,336000,0,'Tigray 2021-22 (disputed by Ethiopia)',DW+'; low McGowan study (28% of 102,000)',W),
('NGA','famine',131000,340000,340000,0,'Northeast Nigeria war 2016-19',DW+'; low UNDP, equal share by year',W),
('SSD','famine',102000,102000,193000,0,'War hunger and disease','LSHTM 193,000 for Dec 2013-Apr 2018; 28 of 53 months','https://www.lshtm.ac.uk/newsevents/news/2018/war-south-sudan-estimated-have-led-almost-400000-excess-deaths'),
('CAF','famine',50000,100000,100000,0,'War and state collapse 2020-23, mostly disease',DW+'; low is half (assumption)',W),
('SYR','famine',33000,67000,67000,0,'War and siege, 8 of the 12 years 2012-23',DW+'; low is half (assumption)',W),
('SDN','famine',1159,51000,522000,0,'Famine 2024-25','UK government estimate of 100 a day (Aug 2024) carried to end 2025, an assumption; low local reports; high Sudanese doctors union','https://en.wikipedia.org/wiki/Famine_in_Sudan_(2024%E2%80%93present)'),
('PSE','famine',269,12675,51510,0,'Gaza, hunger and disease to Aug 2025','Spagat et al. survey extended, via World Peace Foundation; low certified malnutrition deaths','https://worldpeacefoundation.org/blog/how-many-people-have-died-of-famine-in-gaza-updated/'),
('PRK','famine',1100,1230,1230,0,'Starvation deaths','South Korean intelligence: 110 a year on average, 240 in Jan-Jul 2023','https://www.bssnews.net/news/142519'),
('PRK','custody',24000,35000,121000,0,'Political prison camps','80,000-120,000 prisoners (UN inquiry) x 3-4% dying a year (former guard), my calculation; high 400,000 deaths 1981-2013 (US Congress resolution)','https://www.nkhiddengulag.org/victims.html'),
('SYR','custody',2929,2929,2929,1,'Deaths under torture, documented','Syrian Network for Human Rights','https://snhr.org/'),
('NGA','custody',2500,5000,5000,0,'Military detention','Amnesty: 10,000 in the decade to 2020, half counted from 2016; low is half (assumption)','https://www.irishtimes.com/news/world/africa/at-least-10-000-died-in-military-detention-in-nigeria-report-1.4264068'),
('EGY','custody',974,974,974,0,'Prison deaths','Human Rights Egypt: 1,266 in 2013-25, equal share by year','https://www.newarab.com/news/egypt-detainee-death-adds-mounting-rights-violations'),
('SLV','custody',554,554,554,1,'Prison deaths since March 2022','Socorro Juridico Humanitario',''),
('HTI','custody',347,347,347,1,'Prison deaths, mostly hunger and disease, 2022 to Sept 2023','UN expert via HaitiLibre; Human Rights Watch','https://www.hrw.org/world-report/2024/country-chapters/haiti'),
('CHN','custody',294,294,294,0,'Xinjiang detention 2017-18, partial','Xinjiang Victims Database from leaked files (AP)','https://abcnews.com/International/wireStory/research-group-releases-new-partial-count-deaths-custody-138848125'),
('MMR','custody',223,223,223,1,'Prisoners since the 2021 coup, without 59 earthquake deaths','Political Prisoners Network',''),
('RUS','custody',170,170,170,1,'Ukrainian prisoners of war and civilians held by Russia','OHCHR: 42 POWs, 38 civilians, 90 detained civilians executed','https://ukraine.ohchr.org/'),
('ISR','custody',98,98,98,1,'Palestinian detainees, Oct 2023 to late 2025','Physicians for Human Rights Israel',''),
('YEM','custody',68,68,68,0,'Houthi prisons, torture','113 for Sept 2014-Jan 2018, share by year','https://www.newarab.com/news/rights-group-113-killed-under-torture-houthi-prisons'),
('IRN','custody',37,37,37,0,'Deaths in custody','Amnesty: 72 for 2010-Sept 2021, share by year','https://www.amnesty.org/en/latest/news/2021/09/iran-a-decade-of-deaths-in-custody-unpunished-amid-systemic-impunity-for-torture/'),
('CHN','executed',10000,20200,20200,0,'Death penalty (state secret)','Dui Hua: about 2,000 a year 2016-18, carried forward; low is half (assumption)','https://duihua.org/?p=221'),
('VNM','executed',850,1220,1470,0,'Death penalty (state secret)','Justice minister: 122 in 2018, carried across; low 85, high 147 a year','https://www.law.ox.ac.uk/sites/default/files/2026-09/Vietnam%20Country%20Report%20DPRU.pdf'),
('PRK','executed',197,197,197,0,'Known executions or death sentences','Transitional Justice Working Group, documented cases only','https://www.upi.com/Top_News/World-News/2026/04/28/North-Korea-executions-pandemic-K-drama-media-Transtional-Justice-Working-Group/8601777360072/'),
('PHL','executed',6252,8600,30000,0,'Drug war killings from July 2016','UN human rights office; low government; high ICC prosecutor','https://news.un.org/en/story/2020/06/1065582'),
('VEN','executed',6856,6856,18000,0,'Killings in security operations 2018 to May 2019','UN human rights office; high Human Rights Watch, since 2016','https://www.hrw.org/news/2019/09/18/venezuela-extrajudicial-killings-poor-areas'),
('BGD','executed',1439,1439,1439,0,'Extrajudicial killings','Odhikar: 2,699 in 15 years, equal share by year','https://www.bonikbarta.com/home/news_description/394793/2699-Extrajudicial-Killings-677-Enforced-Disappearances-in-15-Years'),
('SAU','executed',655,655,655,0,'Ethiopian migrants killed at the border 2022-23','Human Rights Watch','https://www.hrw.org/news/2023/08/21/saudi-arabia-mass-killings-migrants-yemen-border')]
for c,n in ex.items():X.append((c,'executed',n,n,n,1,'Death penalty, confirmed cases','Amnesty International yearly reports 2016-2025 (minimums)','https://www.amnesty.org/'))
KS=('famine','custody','executed')
def full():
  R=cls2();B={r['c']:r for r in R}
  for r in R:
    r['e']={(k,s):[0,0,0] for k in KS for s in(0,1)}
  for c,k,lo,be,hi,s,*_ in X:
    for j,v in enumerate((lo,be,hi)):B[c]['e'][k,s][j]+=v
  for r in R:
    q=1e4/r['p2'];r['er']={ks:[x*q for x in v] for ks,v in r['e'].items()}
    r['weak'],r['new']=[sum(r['er'][k,0][j] for k in KS) for j in range(3)],[r['tot']+sum(sum(r['er'][k,s][j] for k in KS for s in(0,1)) for _ in[0]) for j in range(3)]
    r['solid']=r['tot']+sum(r['er'][k,1][1] for k in KS)
  return R
if __name__=='__main__':
  import statistics as st
  print('Amnesty remainder (bare + countries counted as 2 each)',chk)
  R=full()
  for key in('i','g'):
    G=collections.defaultdict(list);[G[r[key]].append(r) for r in R]
    for g,v in sorted(G.items(),key=lambda q:-st.mean(r['new'][1] for r in q[1])):
      a=lambda f:round(st.mean(f(r) for r in v),2)
      print(key,g,len(v),'old',a(lambda r:r['tot']),'solid',a(lambda r:r['solid']),'new lo/be/hi',[a(lambda r:r['new'][j]) for j in range(3)],{k:a(lambda r:r['er'][k,0][1]+r['er'][k,1][1]) for k in KS},[(r['n'],round(100*r['new'][1]/sum(x['new'][1] for x in v))) for r in sorted(v,key=lambda r:-r['new'][1])[:3]])
  for r in sorted(R,key=lambda r:-r['new'][1])[:22]:print(r['n'],round(r['tot'],2),round(r['new'][1],2))
