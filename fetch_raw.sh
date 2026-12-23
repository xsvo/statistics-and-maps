#!/bin/sh
# Downloads the raw inputs that can be fetched automatically into raw/ and links them into the script folders.
# About 1.5 GB unpacked. Two files must be added by hand; see REPRODUCE.md.
set -e
cd "$(dirname "$0")"
mkdir -p raw && cd raw
mkdir -p ged/ged261-csv npm cow cow2/nmc cow2/Intra-State-Wars-v5.1 pts unhcr nobel tmp

curl -fL https://ucdp.uu.se/downloads/ged/ged261-csv.zip -o tmp/ged.zip
unzip -o -q tmp/ged.zip -d ged/ged261-csv

clone() { [ -d "$2" ] || git clone --depth 1 "https://github.com/$1" "$2"; }
clone Avalon2222/global-conflict-tracker avalon2222/global-conflict-tracker
clone Suraj317github/faiths-of-the-world suraj317github/faiths-of-the-world
clone datasets/population datasets/population
clone vdeminstitute/vdemdata vdeminstitute/vdemdata
curl -fL https://registry.npmjs.org/world-atlas/-/world-atlas-2.0.2.tgz | tar xz -C npm

cow=https://correlatesofwar.org/wp-content/uploads
curl -fL $cow/WRP_national.csv -o cow/wrp.csv
curl -fL $cow/Inter-StateWarData_v4.0.csv -o cow2/Inter-StateWarData_v4.0.csv
curl -fL $cow/Extra-StateWarData_v4.0.csv -o cow2/Extra-StateWarData_v4.0.csv
curl -fL $cow/Intra-State-Wars-v5.1.zip -o tmp/intra.zip
unzip -o -q tmp/intra.zip -d cow2/Intra-State-Wars-v5.1
curl -fL $cow/NMCv7.zip -o tmp/nmc.zip
unzip -o -q tmp/nmc.zip -d tmp/nmc
unzip -o -q tmp/nmc/NMCv7/NMC-v7-abridged.zip -d cow2/nmc

curl -fL https://www.politicalterrorscale.org/Data/Files/PTS-2026.csv -o pts/PTS-2026.csv
unhcr=https://api.unhcr.org/population/v1
curl -fL "$unhcr/population/?limit=10000&yearFrom=2016&yearTo=2025&coo_all=true" -o unhcr/pop.json
curl -fL "$unhcr/idmc/?limit=10000&yearFrom=2016&yearTo=2025&coo_all=true" -o unhcr/idmc.json
curl -fL "$unhcr/unrwa/?limit=1000&yearFrom=2016&yearTo=2025" -o unhcr/unrwa.json

curl -fL "https://api.nobelprize.org/2.1/laureates?limit=1100" -o nobel/nob.json
wb() { curl -fL "https://api.worldbank.org/v2/country/all/indicator/$1?format=json&date=2016:2025&per_page=5000" -o "nobel/$2"; }
wb IP.PAT.RESD wb_IP.PAT.RESD.json
wb SP.POP.SCIE.RD.P6 wb_SP.POP.SCIE.RD.P6.json
wb NY.GDP.PCAP.PP.KD wb_NY.GDP.PCAP.PP.KD.json
wb BX.GSR.ROYL.CD wb_ROY.json
curl -fL "https://ourworldindata.org/grapher/population.csv?useColumnShortNames=true" -o nobel/pop.csv

rm -r tmp
cd ..
ln -sfn ../../raw conflict-and-religion/scripts/raw
ln -sfn ../../raw/nobel nobel-by-country/scripts/raw
