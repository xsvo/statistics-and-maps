#!/bin/sh
# Rebuilds every chart in this folder as SVG, plus its data file, into out/.
# Needs raw/ to be filled first; see ../../REPRODUCE.md.
set -e
cd "$(dirname "$0")"
mkdir -p out
P='[["#FFFFFF","#FFE985","#F2BC00"],["#CDB4F7","#F0A090","#EE7A10"],["#7A2BE0","#D048B0","#E0000C"]]'
python3 prepare.py
python3 vd.py
python3 map4.py out/muslim-share-vs-conflict-map-v4 "$P"
cp out/muslim-share-vs-conflict-map-v4_data.csv v3_data.csv
cp out/muslim-share-vs-conflict-map-v4_data.csv v4_data.csv
python3 srcs.py
python3 rep.py
python3 denom.py out/sunni-shia-conflict-comparison-v2
python3 chr_plot.py out/christian-denominations-conflict-comparison
python3 rel_plot.py out/world-religions-conflict-ranking
python3 all_plot.py
python3 two_plot.py 1
python3 two_plot.py 2
python3 custody.py
python3 hist2_csv.py
python3 hist2_plot.py
python3 ideo_plot3.py
python3 cow_totals.py
