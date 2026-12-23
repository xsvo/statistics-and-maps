import json,re,collections
W=json.load(open('raw/wiki.json'));L={l['id']:l for l in json.load(open('raw/nob.json'))['laureates']}
wd=collections.defaultdict(set)
for b in json.load(open('raw/q2.json'))['results']['bindings']:
  wd[b['nid']['value']].add((b['ty']['value'],b.get('sg',{}).get('value','').split('/')[-1],b.get('sLabel',b['s'])['value']))
def clean(x):
  x=re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->','',x,flags=re.S)
  y=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]|]*)\]\]',r'\1',x);return y
M={}
for i,(t,x) in W.items():
  c=clean(x);g=L[i]['gender']
  box=re.search(r'\|\s*spouses?\s*=\s*([^\n]*(?:\n(?!\s*\|)[^\n]*)*)',c)
  box=bool(box and re.search(r'[A-Za-z]{3}',box[1]))
  body=re.sub(r'\{\{[^{}]*\}\}','',c)
  # laureate's own marriage phrases
  own='his' if g=='male' else 'her';pr='he' if g=='male' else 'she';sp='wi(?:fe|dow)' if g=='male' else '(?:husband|widower)'
  ln=re.escape(L[i].get('familyName',L[i]['knownName'])['en'])
  pat=rf"\b{own} (?:\w+[ -]){{0,2}}{sp}\b|\b(?:{pr}|{ln}) (?:\w+ ){{0,3}}(?:married|wed)\b(?! couple)|\b(?:{pr}|{ln}) (?:was|is|got|has been) (?:\w+ )?married (?:to|with|in|twice|three)|\bmarri(?:ed|age) (?:to |with )[A-Z]|\b{pr} (?:and {own} \w+ )?(?:had|has|have) (?:\w+ ){{0,2}}(?:children|sons?|daughters?)|\bmarried (?:[A-Z]|{pr})|\b{own} (?:(?:two|three|four|five|six|only|eldest|older|younger|first|second) )?(?:children|daughters?|sons?)\b"
  m=re.search(pat,body)
  nv=[body[max(0,k.start()-160):k.end()+200].replace('\n',' ') for k in re.finditer(r'(?:never|not|un)[ -]?(?:been )?(?:marr(?:y|ied)|wed\b)|bachelor(?! of|\'s|’s|s degree| degree|s of)|spinster|single all|remained single|no (?:wife|children)|celiba',body)]
  M[i]=dict(t=t,g=g,box=box,m=body[max(0,m.start()-50):m.end()+60].replace('\n',' ') if m else None,wd=sorted(wd.get(i,[])),nv=nv)
json.dump(M,open('raw/fam.json','w'))
if __name__=='__main__':
  k=collections.Counter()
  for i,r in M.items():
    s=[a for a in r['wd'] if a[0]=='spouse' or a[0]=='child' or a[0]=='nchild']
    k[(r['g'],bool(s),r['box'],bool(r['m']))]+=1
  print(k)
  no=[i for i,r in M.items() if not(r['box'] or r['m'] or any(a[0] in('spouse','child','nchild') for a in r['wd']))]
  print('nofam',len(no),[M[i]['t'] for i in no])
  print('--- text only sample');import random;random.seed(1)
  to=[i for i,r in M.items() if r['m'] and not r['box'] and not r['wd']];print(len(to))
  for i in random.sample(to,40):print(M[i]['t'],'|',M[i]['m'])
  print('--- same-gender spouse');[print(r['t'],r['wd']) for r in M.values() if any(a[0]=='spouse' and a[1]==('Q6581097' if r['g']=='male' else 'Q6581072') for a in r['wd'])]
