# strict own-family test, then other-language Wikipedias for the rest
import json,re,subprocess,time,sys
sys.path.insert(0,'.')
from fam import W,L,wd,clean
A={}
def strict(i):
  t,x=W[i];c=clean(x);g=L[i]['gender']
  if any(a[0]=='spouse' and a[2] for a in wd.get(i,[])):return 'wikidata spouse'
  b=re.search(r'\|\s*spouses?\s*=[ \t]*([^\n]*(?:\n(?!\s*\|)[^\n]*)*)',c)
  if b and re.search(r'[A-Za-z]{3}',re.sub(r'\{\{|marriage|plainlist|ubl|unbulleted list','',b[1])):return 'infobox spouse'
  if any(a[0] in('child','nchild') for a in wd.get(i,[])) :return 'wikidata child'
  body=re.sub(r'\{\{[^{}]*\}\}','',c)
  ln=re.escape((L[i].get('familyName') or L[i]['knownName'])['en'].split()[-1]);pr='[Hh]e' if g=='male' else '[Ss]he'
  sub=rf"(?:\b{pr}|\b{ln})"
  for p in(rf"{sub} (?:(?:had|first|then|later|also|has|soon|secondly|remarried|subsequently) ){{0,2}}married (?!couple)",rf"{sub} (?:is|was|has been|had been|got|were) (?:\w+ )?married\b",rf"{sub} (?:and {('his wife' if g=='male' else 'her husband')})",rf"{sub}(?:'s|’s) (?:\w+ )?(?:wife|widow|husband|marriage)",rf"{sub} (?:met|lives? with|lived with) {'his' if g=='male' else 'her'} (?:\w+ )?(?:wife|husband)",rf"{sub} (?:has|had|have) (?:\w+ ){{1,2}}(?:children|sons?|daughters?)"):
    m=re.search(p,body)
    if m:return 'text: '+body[max(0,m.start()-20):m.end()+60].replace('\n',' ')
if __name__=='__main__':
  A={i:strict(i) for i in W};R=[i for i in W if not A[i]];print('rest',len(R))
  Q=[L[i]['wikidata']['id'] if 'wikidata' in L[i] else None for i in R]
  UA='User-Agent: chart-research-script/1.0'
  def api(host,**d):
    a=['curl','-sS','-H',UA,f'https://{host}/w/api.php'];[a.extend(['--data-urlencode',f'{k}={v}']) for k,v in d.items()]
    for k in range(6):
      r=subprocess.run(a,capture_output=True,text=True).stdout
      try:return json.loads(r)
      except Exception:time.sleep(5*(k+1))
  q='SELECT ?nid ?l ?t WHERE { VALUES ?nid {'+' '.join(f'"{i}"' for i in R)+'} ?p wdt:P8024 ?nid. ?a schema:about ?p; schema:isPartOf ?s; schema:name ?t. VALUES (?s ?l) {(<https://de.wikipedia.org/> "de")(<https://fr.wikipedia.org/> "fr")(<https://es.wikipedia.org/> "es")(<https://sv.wikipedia.org/> "sv")(<https://it.wikipedia.org/> "it")} }'
  r=json.loads(subprocess.run(['curl','-sS','-H',UA,'-H','Accept: application/sparql-results+json','--data-urlencode','query='+q,'https://query.wikidata.org/sparql'],capture_output=True,text=True).stdout)['results']['bindings']
  out={i:{} for i in R}
  for lang in('de','fr','es','sv','it'):
    T={b['t']['value']:b['nid']['value'] for b in r if b['l']['value']==lang};k=list(T)
    for j in range(0,len(k),40):
      d=api(lang+'.wikipedia.org',action='query',prop='revisions',rvprop='content',rvslots='main',format='json',formatversion='2',titles='|'.join(k[j:j+40]))
      if not d:print('LOST',lang,j);continue
      for p in d['query']['pages']:
        if 'revisions' in p:out[T[p['title']]][lang]=p['revisions'][0]['slots']['main']['content']
  json.dump(out,open('raw/other.json','w'));json.dump(A,open('raw/strict.json','w'))
