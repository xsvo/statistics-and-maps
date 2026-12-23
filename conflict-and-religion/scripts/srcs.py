import csv,collections,pickle
csv.field_size_limit(10**9)
R=[]
for r in csv.DictReader(open('raw/ged/ged261-csv/GEDEvent_v26_1.csv',encoding='utf-8',errors='replace')):
  c=r['country']
  if c=='Israel' and r['adm_1'] in('Gaza Strip','West Bank'): c='Palestine'
  R.append((r['type_of_violence'],r['conflict_new_id'],r['conflict_name'],r['dyad_name'],r['side_a'],r['side_b'],c,int(r['year']),int(r['low']),int(r['best']),int(r['high']),r['source_original'],r['source_office'],r['source_article'][:300],r['number_of_sources'],r['id']))
pickle.dump(R,open('ev.pkl','wb'))
S=collections.Counter();n=collections.Counter()
for r in R:
  if r[0]!='3': S[r[11].strip()]+=r[9];n[r[11].strip()]+=1
print(len(S),sum(S.values()),S[''])
for k,v in S.most_common(230): print(v,n[k],repr(k[:110]))
print('=== big events'); 
for r in sorted([r for r in R if r[0]!='3'],key=lambda r:-r[9])[:40]: print(r[9],r[8],r[10],r[2],r[6],r[7],repr(r[11][:130]),'|',r[13][:130])
