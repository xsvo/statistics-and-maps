import subprocess,json,sys,csv
sys.path.insert(0,'.')
import country_converter as coco,logging;logging.disable(50)
R=list(csv.DictReader(open('../../conflict-and-religion/data/political-systems-religions-all-deaths-data.csv')))
c2=[coco.convert(r['code'],to='ISO2') for r in R]
B="https://api.openalex.org/works?filter=publication_year:2016-2025,type:article,is_retracted:false,primary_topic.domain.id:1%%7C3%%7C4%s&group_by=authorships.countries&per-page=200"
def q(f):
  j=json.loads(subprocess.run(['curl','-sS',B%f],capture_output=True,text=True).stdout)
  return {g['key'].split('/')[-1]:g['count'] for g in j['group_by']}
out={}
for k,f in(('all',''),('top10',',citation_normalized_percentile.is_in_top_10_percent:true'),('top1',',citation_normalized_percentile.is_in_top_1_percent:true')):
  d=q(f);miss=[c for c in c2 if c not in d]
  if miss:e=q(f+',authorships.countries:'+'%7C'.join(miss));d.update({c:e.get(c,0) for c in miss})
  out[k]=d;print(k,len(d),'filled',{c:d[c] for c in miss},sorted(d.items(),key=lambda q:-q[1])[:14])
json.dump(out,open(sys.argv[1],'w'))
