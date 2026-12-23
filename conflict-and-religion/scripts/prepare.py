"""Rebuilds two V-Dem extracts that the other scripts read.

Written on 2026-12-23 for this repository. The original extraction step for
vdem_ideo.csv was not saved, so its columns are taken from how ideo.py and
mix.py use the file.
"""
import pyreadr

vdem = next(iter(pyreadr.read_r('raw/vdeminstitute/vdemdata/data/vdem.RData').values()))
columns = ['country_name', 'country_text_id', 'COWcode', 'year', 'v2x_regime', 'v2x_ex_hereditary', 'e_pop']
vdem[vdem.year >= 1900][columns].to_csv('vdem_ideo.csv', index=False)
