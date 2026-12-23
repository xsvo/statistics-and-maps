import csv,collections,json
csv.field_size_limit(10**9)
C=collections.Counter();adm=collections.Counter();W=[];BZ=collections.Counter()
for r in csv.DictReader(open('raw/ged/ged261-csv/GEDEvent_v26_1.csv',encoding='utf-8',errors='replace')):
  if 2016<=int(r['year'])<=2025 and r['type_of_violence'] in '12':
    b=int(r['best']);C[r['country']]+=b
    if r['country']=='Israel': adm[r['adm_1'],r['adm_2']]+=b;W.append((b,r['year'],r['date_start'],r['date_end'],r['where_prec'],r['where_coordinates'],r['adm_1'],r['adm_2'],r['latitude'],r['longitude'],r['side_a'],r['side_b'],r['deaths_a'],r['deaths_b'],r['deaths_civilians']))
json.dump([C,W],open('ged.json','w'))
print(sum(C.values()));print(C.most_common(70))
for k,v in adm.most_common(40): print(k,v)
print('no adm');
for w in sorted(W,reverse=True): 
  if w[6]=='' and w[0]>=5: print(w)
