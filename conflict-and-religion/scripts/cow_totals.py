"""Totals calculated from Correlates of War battle deaths, 1900-1988, after each
side's losses were assigned to the governments they fought (see deaths.py).

The project's terms do not allow its records to be passed on, so single wars are
not listed. Governments held responsible in only one war are added together.
"""
import collections
import csv
from calc import NAME, REC, relg, yrs
from mus import ideo_m

NM = {'Democracy': 'Liberal and electoral democracy', 'Islamic rule': 'Muslim-majority countries',
      'Fascist': 'Fascist and Nazi', 'Monarchy': 'Ruling monarchy',
      'Other authoritarian': 'Other military or authoritarian', 'Other': 'Folk and other religions'}
PERIODS = [(1900, 1918), (1919, 1945), (1946, 1988)]
rows = [r for r in REC if r['src'].startswith('COW') and r['b'] >= r['a']]

government = collections.defaultdict(lambda: [set(), 0])
for r in rows:
    government[r['c']][0].add(r['lab'])
    government[r['c']][1] += r['be']
several = {c: v for c, v in government.items() if len(v[0]) > 1}
single = [v for c, v in government.items() if len(v[0]) == 1]
with open('out/correlates-of-war-totals-by-government.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['government', 'cow_code', 'wars', 'battle_deaths_attributed_1900_1988'])
    for c, (wars, deaths) in sorted(several.items(), key=lambda kv: -kv[1][1]):
        w.writerow([NAME.get(c, c), c, len(wars), round(deaths)])
    w.writerow([f'{len(single)} governments with one war each', '', '', round(sum(v[1] for v in single))])

groups = collections.Counter()
for r in rows:
    years = list(yrs(r))
    for y in years:
        period = next(p for p in PERIODS if p[0] <= y <= p[1])
        deaths = r['be'] / len(years)
        kind = ideo_m(r['c'], y)
        groups['government type', NM.get(kind, kind), period] += deaths
        faith = relg(r['c'], y) or 'Christian'
        groups['largest religion', NM.get(faith, faith), period] += deaths
with open('out/correlates-of-war-totals-by-group.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['grouped_by', 'group', 'from', 'to', 'battle_deaths_attributed'])
    for (by, group, (a, b)), deaths in sorted(groups.items()):
        w.writerow([by, group, a, b, round(deaths)])
print('COW total', round(sum(r['be'] for r in rows)), 'by group', round(sum(v for k, v in groups.items() if k[0] == 'government type')))
