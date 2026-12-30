# How to rerun the charts

On 23 December 2026 the raw inputs were downloaded again and the scripts rerun. "Identical" means the new data file and SVG matched the published ones exactly, before some figures were withheld for publication and ignoring embedded file metadata.

| Charts | Can it be rerun? | Result |
|---|---|---|
| 1 to 9 | Yes, from public downloads | Identical |
| 10, 11 | The drawing can. The numbers are typed into `draw.py`, so the gathering of them cannot | Identical |
| 12 | Yes, from public downloads. OpenAlex changes over time, so later runs may differ | Data identical; SVG differs only in the order of pattern definitions |
| 13 | Yes, from public downloads. The original Wikidata query was not saved, so it was rewritten. Wikipedia and Wikidata change over time | Data identical after the correction listed in [CORRECTIONS.md](CORRECTIONS.md) |
| 14 | **No.** The build scripts were not saved | Not rerun |

The [world-data](world-data/README.md) folder has no scripts here. Its figures can be checked against the linked sources, but not rerun.

An identical rerun shows that the files match the scripts. It does not show that the choices, hand-entered numbers or sources are right. Those are what most need checking. Charts 7 to 9 were corrected on 30 December 2026, so they match the current scripts and not the 23 December files.

The PNG files were made by taking a screenshot of each SVG in Chrome, using the Inter font. Text may shift without that font.

## Steps

```sh
pip install -r requirements.txt
./fetch_raw.sh
# charts 1 to 9
./conflict-and-religion/scripts/run_all.sh
# chart 12
cd nobel-by-country/scripts && mkdir -p out && python3 oa.py raw/oa.json && python3 plot.py out/nobel
# chart 13
(cd ../../nobel-by-gender-and-sexuality/scripts && ./run_all.sh)
# charts 10 and 11
cd ../../ethnic-groups/scripts && mkdir -p out && python3 draw.py 1 && python3 draw.py 2
```

Results go into an `out` folder beside the scripts. `fetch_raw.sh` downloads files under their owners' terms; see [SOURCES.md](SOURCES.md) before sharing them.

## Two small input files

`tmk-values.csv` (chart 6) and `pew-2011-christian-denominations.txt` (charts 3 to 9) were typed in by hand from the sources named in [SOURCES.md](SOURCES.md). Check them against the originals.

## Things to know about the scripts

- They were written quickly to make these charts, and are dense and hardly commented.
- Folder paths were changed for publication. `prepare.py` is new: the original step that extracted V-Dem columns was not saved.
- Religion and part of the UCDP data were first read from public GitHub copies ([faiths-of-the-world](https://github.com/Suraj317github/faiths-of-the-world), [global-conflict-tracker](https://github.com/Avalon2222/global-conflict-tracker)), and still are in `an.py` and `map4.py`. The UCDP totals were checked against the official file.
- `map.py` is the first version of the map. It stays only because `rel_plot.py` imports it.

## Good places to start an audit

1. `tiers.py`: the keyword rules deciding which sources are "independent" (chart 5).
2. `ideo.py`: the hand-coded lists of communist, fascist, monarchy and democratic periods (chart 6).
3. `deaths.py`: the world war splits and the older death tolls (chart 6).
4. `extra.py` and `inflict.py`: every added estimate, with its low, best and high (charts 7 to 9).
5. `draw.py`: the 15 peoples and six countries, typed in by hand (charts 10 and 11).
