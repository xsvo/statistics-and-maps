import json,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor
D='raw/'
L=[l for l in json.load(open(D+'nob.json'))['laureates'] if 'orgName' not in l and any(int(p['awardYear'])<=2025 for p in l['nobelPrizes'])]
T=[l['wikipedia']['slug'].replace('_',' ') if 'wikipedia' in l else l['knownName']['en'] for l in L]
import urllib.parse
T=[urllib.parse.unquote(t) for t in T]
def go(i):
  ch=T[i:i+40]
  for k in range(6):
    r=subprocess.run(['curl','-sS','-H','User-Agent: chart-research-script/1.0','https://en.wikipedia.org/w/api.php','--data-urlencode','titles='+'|'.join(ch),'-d','action=query&prop=revisions&rvprop=content&rvslots=main&redirects=1&format=json&formatversion=2'],capture_output=True,text=True)
    try:return json.loads(r.stdout)['query']
    except Exception:
      if k==0:print(i,r.stdout[:120],r.stderr[:100])
      time.sleep(4*(k+1))
with ThreadPoolExecutor(2) as e:Q=list(e.map(go,range(0,len(T),40)))
m={};pg={}
for q in Q:
  if not q:print('LOST');continue
  for k in('normalized','redirects'):
    for x in q.get(k,[]):m[x['from']]=x['to']
  for p in q['pages']:
    if 'revisions' in p:pg[p['title']]=p['revisions'][0]['slots']['main']['content']
out={}
for l,t in zip(L,T):
  u=t
  for _ in range(3):u=m.get(u,u)
  if u in pg:out[l['id']]=[u,pg[u]]
  else:print('missing',l['id'],t)
json.dump(out,open(D+'wiki.json','w'));print(len(L),len(out))
