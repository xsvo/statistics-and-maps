import pyreadr
b=pyreadr.read_r('raw/vdeminstitute/vdemdata/data/vdem.RData');d=list(b.values())[0]
k=['country_name','country_text_id','year','v2cltort','v2cltort_ord','v2cltort_osp','v2clkill','v2clkill_ord','v2clkill_osp','v2x_clphy','v2csreprss','v2csreprss_osp','v2csreprss_ord']
k=[c for c in k if c in d];d=d[d.year>=1989][k];d.to_csv('vdem_small.csv',index=False)
print(k,d.year.max(),d[d.year==d.year.max()].shape)
