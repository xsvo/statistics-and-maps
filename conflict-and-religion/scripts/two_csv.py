wr=csv.writer(open(OUT+'-data.csv','w',newline=''));wr.writerow(['country','code','political_system','type_of_democracy','largest_religion','denomination','population_2020']+[k+'_'+q for k in('conflict','civilian_killings','famine','camps_prisons','executions') for q in('strong','estimated')]+['total_deaths','rate_low','rate','rate_high','class'])
for r in sorted(rows,key=lambda r:-r['tot']):wr.writerow([r['n'],r['c'],r['i'],r['dem'],r['g'],r['sub'] or '',round(r['p2'])]+[round(z) for k in K for z in(r['s'][k],r['w'][k][1])]+[round(r['n0'])]+[round(z,4) for z in r['nw']]+[r['q1']])
w=csv.writer(open(OUT+'-sources.csv','w',newline=''));w.writerow('country_responsible,where_the_victims_were,type,low,best,high,source_strength,what,source,link'.split(','))
for q in LL:
  if q[4]:w.writerow([nm[q[0]],nm.get(q[1],'at sea') if MODE==2 else nm[q[0]],q[2],q[3],q[4],q[5],'strong' if q[6] else 'weaker',*q[7:]])
