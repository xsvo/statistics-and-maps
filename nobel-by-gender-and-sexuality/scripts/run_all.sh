#!/bin/sh
# Downloads the Nobel, Wikidata and Wikipedia records and rebuilds chart 13 into out/.
set -e
cd "$(dirname "$0")"
mkdir -p raw out
agent='User-Agent: chart-research-script/1.0'
curl -fsSL 'https://api.nobelprize.org/2.1/laureates?limit=1100' -o raw/nob.json
curl -fsS -H "$agent" -H 'Accept: application/sparql-results+json' --data-urlencode query@wikidata-family.rq https://query.wikidata.org/sparql -o raw/q2.json
python3 wiki.py
python3 fam.py > /dev/null
python3 plot.py out/nobel-and-stem-by-gender-and-sexuality
