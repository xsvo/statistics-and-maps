import json,sys,collections
sys.path.insert(0,'.')
from fam import W,L,wd
from fam2 import strict
A={i:strict(i) for i in W}
byname={W[i][0]:i for i in W}
def ids(*n):return [byname[x] for x in n]
# spouse/child read by hand in the article text where the pattern missed it
for i in '745 392 990 318 803 362 267 452 365 447 1048 358 439 461 156 356 97 200 147 1016 764 511 140 1054 771 701 720 388 436 968 544 998 335 457'.split():A[i]='read by hand'
for i in ids('Jean-Paul Sartre','Odysseas Elytis','Gertrude B. Elion'):A[i]='documented different-sex partner'
DOC=[('Selma Lagerlöf','Lesbian','Letters to Sophie Elkan and Valborg Olander, published after her death','documented by letters or biographers','https://en.wikipedia.org/wiki/Selma_Lagerl%C3%B6f'),
('Jane Addams','Lesbian','Lifelong relationship with Mary Rozet Smith; she never used the label','documented by letters or biographers','https://en.wikipedia.org/wiki/Jane_Addams'),
('Gabriela Mistral','Lesbian','Published letters to Doris Dana; Dana denied the relationship was romantic','documented by letters or biographers, disputed','https://en.wikipedia.org/wiki/Doris_Dana'),
('Maria Ressa','Lesbian','Openly lesbian','said so publicly','https://www.ebar.com/story/66616'),
('Carolyn Bertozzi','Lesbian','Openly lesbian','said so publicly','https://www.ebar.com/story/66616'),
('André Gide','Gay man','Wrote openly about it in his own books','said so publicly','https://en.wikipedia.org/wiki/Andr%C3%A9_Gide'),
('Patrick White','Gay man','Own memoir, Flaws in the Glass (1981)','said so publicly','https://en.wikipedia.org/wiki/Patrick_White'),
('Otto Heinrich Warburg','Gay man','Shared his life with Jacob Heiss for about 50 years; biography by Sam Apple','documented by letters or biographers','https://forward.com/culture/471866/sam-apple-ravenous-otto-warburg-jewish-gay-nazis-cancer-research'),
('Jacinto Benavente','Gay man','Described as gay in several Spanish sources; he did not say so himself','documented by letters or biographers','https://en.wikipedia.org/wiki/Jacinto_Benavente'),
('Svante Pääbo','Bisexual man','Own memoir, Neanderthal Man (2014)','said so publicly','https://en.wikipedia.org/wiki/Svante_P%C3%A4%C3%A4bo'),
('Vicente Aleixandre','Bisexual man','Love letters to Carlos Bousoño; known to friends, never public','documented by letters or biographers','https://en.wikipedia.org/wiki/Vicente_Aleixandre'),
('Thomas Mann','Bisexual man','Own diaries record attraction to men; married with six children. Some biographers say gay','documented by letters or biographers, label disputed','https://en.wikipedia.org/wiki/Thomas_Mann')]
G={}
for n,g,*_ in DOC:G[byname[n]]=g
# Never married and no partner recorded, one source each. Only winners who have died; it describes a record, not an orientation.
import csv
ACT={r['winner']:r for r in csv.DictReader(open('../data/asexual-by-action-winners.csv',encoding='utf-8'))}
WP={'Francis W. Aston':'Francis William Aston','Herbert S. Gasser':'Herbert Spencer Gasser','Sir Cyril Hinshelwood':'Cyril N. Hinshelwood','Georges Pire':'Dominique Pire'}  # names as titled on Wikipedia
ACT=[WP.get(n,n) for n in ACT]
for n in ACT:G[byname[n]]='Asexual by action, '+('men' if L[byname[n]]['gender']=='male' else 'women')
for i in W:
  if i not in G:G[i]=('Straight, ' if A[i] else 'Unknown, ')+('men' if L[i]['gender']=='male' else 'women')
SCI=('Physics','Chemistry','Physiology or Medicine')
sci={i for i in W if any(p['category']['en'] in SCI and int(p['awardYear'])<=2025 for p in L[i]['nobelPrizes'])}
# never-married share at 45-54, US native-born white, Fitch & Ruggles table 2
NM={1850:(5.7,7.3),1860:(5.5,7.8),1870:(5.6,7.6),1880:(7.4,8.3),1890:(8.4,8.2),1900:(9.4,9.5),1910:(11.7,10.2),1920:(12.8,11.0),1930:(11.5,10.5),1940:(10.5,9.7),1950:(8.2,8.3),1960:(7.3,7.3),1970:(6.3,5.4),1980:(5.6,4.2),1990:(5.8,4.6),1999:(7.4,6.6)}
def nm(i):
  y=min(1999,max(1850,int(L[i]['birth']['date'][:4])+50));y=min(NM,key=lambda k:abs(k-y));return NM[y]
def base(S):
  a=sum(nm(i)[0] for i in S)/len(S);b=sum(nm(i)[1] for i in S)/len(S)
  men={'Straight, men':100-8-a,'Gay man':4,'Bisexual man':4,'Asexual by action, men':a}
  wom={'Straight, women':100-5-b,'Lesbian':1,'Bisexual woman':4,'Asexual by action, women':b}
  return {k:v/2 for k,v in {**men,**wom}.items()}
AW=collections.Counter()
for l in L.values():
  for p in l['nobelPrizes']:
    y=int(p['awardYear'])
    if y>2025 or 'orgName' in l:continue
    for per in ['1901']+(['2016'] if y>=2016 else []):
      for c in ['all',p['category']['en']]+(['sci'] if p['category']['en'] in SCI else []):AW[per,c,l['gender']]+=1
ORD=['Straight, men','Straight, women','Gay man','Lesbian','Bisexual man','Bisexual woman','Asexual by action, men','Asexual by action, women']
if __name__=='__main__':
  for nme,S in(('all',set(W)),('sci',sci)):
    c=collections.Counter(G[i] for i in S);b=base(S);r={k:c[k]/b[k] for k in ORD};s=sum(r.values());print(nme,len(S),c)
    for k in ORD:print('  ',k,c[k],round(b[k],2),round(r[k],2),round(100*r[k]/s,1))
  for k in sorted(AW):print(k,AW[k])
  print('unk',[W[i][0] for i in W if G[i]=='Unknown, women'])
