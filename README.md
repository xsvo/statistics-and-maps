# Statistics and maps

Charts on conflict, political systems, religion, ethnicity, science prizes and trade, with the data and scripts behind them, published so that anyone can check them.

The charts, data and scripts were made with Claude, an AI system. The charts have not been independently certified. The world-data CSVs have a separate targeted audit (Cecil GPT Dot). In the data files, "my sum", "my calculation" or "my assumption" means Claude's. If you find a mistake, please open an issue and name the chart, the number and a source.

## Read this first

- **These charts show patterns by group. They do not show that religion, ideology, ethnicity, gender or sexuality caused anything.** Wealth, war, state collapse, foreign invasion, policing and discrimination are not controlled for.
- **A country is not its people.** "Muslim-majority" or "Christian" means the largest religion in a country, not the religion of whoever killed or was killed.
- **The charts do not all count the same thing.** Charts 1 to 4 count battle deaths only. Later charts add killings of civilians, famine, prisons and executions. Some place deaths where they happened, others with the government held responsible. Do not compare numbers between charts without reading how each one counts.
- **Small groups give unstable results.** Several "groups" are one country (Israel, Taiwan, Eswatini) or a handful of people.
- **The 44% fascist share in [chart 12](#12-nobel-prizes-and-useful-science-by-politics-and-religion) rests on 8 winners and is misleading on its own.** Read the warning there first.
- Diagonal lines on a chart mark weaker sources, estimates, or too few cases.

More detail: [where each number comes from and what was withheld](SOURCES.md) · [how to rerun it](REPRODUCE.md) · [corrections and replaced versions](CORRECTIONS.md) · [license](LICENSE.md)

## Contents

1. [Muslim share and conflict](#1-muslim-population-share-and-conflict)
2. [Sunni and Shia countries](#2-battle-deaths-in-sunni-and-shia-countries)
3. [Christian denominations](#3-battle-deaths-by-christian-denomination)
4. [World religions ranking](#4-world-religions-and-armed-conflict)
5. [Conflict deaths by religion, 1989–2025](#5-conflict-deaths-and-killings-of-civilians-19892025)
6. [Religions and ideologies, 1900–2025](#6-deaths-under-religions-and-ideologies-19002025)
7. [All deaths by political system and religion](#7-conflict-famine-camps-and-executions-20162025)
8. [Deaths caused at home](#8-deaths-countries-cause-at-home-20162025)
9. [Deaths inflicted on other countries](#9-deaths-inflicted-on-other-countries-20162025)
10. [Peoples killed](#10-peoples-who-lost-the-largest-share-to-killing-20162025)
11. [Crime, police and prison by ethnic group](#11-crime-police-and-prison-by-ethnic-group-20162025)
12. [Nobel Prizes by politics and religion](#12-nobel-prizes-and-useful-science-by-politics-and-religion)
13. [Nobel Prizes by gender and sexuality](#13-nobel-prizes-and-stem-by-gender-and-sexuality)
14. [Interactive trade map](#14-who-makes-what-the-world-needs)

**What is missing:** [everything left out, why, and where to get it (Claude Opus 5.6)](OMISSIONS.md).

**Also here, without charts:** [Cited world-data audit (Cecil GPT Dot)](world-data/AUDIT-2026-12-24.md) · [data by country and year](world-data/README.md) on prisons, births, disease, legal ages, surveys, democracy, trade and conflict.

---

## 1. Muslim population share and conflict

![World map and dot chart of Muslim population share against battle deaths per person](conflict-and-religion/charts/muslim-share-vs-conflict-map-v4.png)

- **Data:** [map-data.csv](conflict-and-religion/data/map-data.csv) · **Script:** `map4.py`
- **Sources:** UCDP Georeferenced Event Dataset 26.1 (deaths), Pew Research Center 2020 (religion), Natural Earth via world-atlas (borders).
- **Method:** battle-related deaths per 100,000 people a year, 2016–2025, state-based and non-state conflict. Deaths count where they happened.
- **Weak points:** the cut-offs (0.1 and 1 death per 100,000) were chosen for this chart and are not UCDP's. Killings aimed only at civilians are left out. Ukraine and Ethiopia are 46% of all deaths. Crimea is drawn with Ukraine.
- **Corrected:** earlier versions gave Israel and Palestine one joint rate. They are now split by event location, using hand-entered totals of 788 and 62,626.

## 2. Battle deaths in Sunni and Shia countries

![Battle deaths in Muslim-majority countries by larger denomination](conflict-and-religion/charts/sunni-shia-conflict-comparison-v2.png)

- **Data:** [sunni-shia-data.csv](conflict-and-religion/data/sunni-shia-data.csv) · **Script:** `denom.py`
- **Sources:** UCDP GED 26.1; Pew 2009 ranges for the Shia share; US State Department for Oman.
- **Method:** 53 countries over 50% Muslim, grouped by larger denomination. Lebanon and Oman are kept apart because neither group clearly leads.
- **Weak points:** only 4 countries are Shia-larger, so no reliable link can be found either way (permutation test, p = 0.38). The Shia shares are from 2009, and countries Pew does not list are set at 0–1%.
- **Corrected:** same Israel and Palestine split as chart 1.

## 3. Battle deaths by Christian denomination

![Battle deaths in Christian-majority countries by larger denomination](conflict-and-religion/charts/christian-denominations-conflict-comparison.png)

- **Data:** [christian-denominations-data.csv](conflict-and-religion/data/christian-denominations-data.csv) · **Script:** `chr_plot.py`
- **Sources:** UCDP GED 26.1; Pew's *Global Christianity* (2011, for 2010) and Pew 2020.
- **Method:** 119 countries over 50% Christian. Near-even countries go with the slightly larger group and are drawn as hollow dots.
- **Weak points:** Ukraine and Ethiopia are 98% of the Orthodox group's deaths. The groups do not differ reliably (permutation test, p = 0.43). Denomination shares are from 2010.

## 4. World religions and armed conflict

![Ranking of world religions by battle deaths per person, with a map](conflict-and-religion/charts/world-religions-conflict-ranking.png)

- **Data:** [world-religions-data.csv](conflict-and-religion/data/world-religions-data.csv) · **Script:** `rel_plot.py`
- **Sources:** UCDP GED 26.1, Pew 2020, 2011 and 2009.
- **Method:** 200 countries and territories, each under its largest religious group. Rates pool all people in the group.
- **Weak points:** the order depends on the measure. Per person, Christian (3.4) and Muslim (3.2) countries are nearly level. Counting countries instead, 28% of Muslim and 8% of Christian ones have high conflict. Battle deaths only.

## 5. Conflict deaths and killings of civilians, 1989–2025

![Deaths by largest religion split by named conflict, 1989 to 2025](conflict-and-religion/charts/conflict-deaths-by-religion-1989-2025-v2.png)

- **Data:** [conflicts and killings](conflict-and-religion/data/conflicts-and-civilian-killings-1989-2025.csv), [largest religion by year](conflict-and-religion/data/country-religion-by-year.csv), [second-source checks](conflict-and-religion/data/second-source-checks.csv) · **Scripts:** `tiers.py`, `hist.py`, `hgrp.py`, `hist2_csv.py`, `hist2_plot.py`
- **Sources:** UCDP GED 26.1; World Religion Project (religion to 2009); Pew (from 2010); World Bank (population).
- **Method:** a death is kept only if every source UCDP names for it is independent of the armies, governments and rebels involved.
- **Weak points:**
  - The source rule removes most deaths: 29% of deaths pass in the Christian group and 36% in the Muslim group.
  - Rwanda keeps 111,700 of UCDP's 759,600 deaths, so the genocide is badly understated here.
  - Sources were sorted by keyword rules, so some are misfiled. `tiers.py` holds the rules and is a good place to look for errors.
  - Five of the seven conflicts checked against a second source disagree widely.
  - Which group is higher changes with the measure: Christian in total, Muslim per person.

## 6. Deaths under religions and ideologies, 1900–2025

![Deaths caused by governments by ideology and religion, evened out for time in power](conflict-and-religion/charts/deaths-by-ideology-and-religion-v3.png)

- **Data:** [summary](conflict-and-religion/data/deaths-by-ideology-and-religion-v3-summary.csv), [events](conflict-and-religion/data/deaths-by-government-events-v3.csv) (Correlates of War rows withheld, see [SOURCES.md](SOURCES.md)), totals from those rows [by government](conflict-and-religion/data/correlates-of-war-totals-by-government.csv) and [by group](conflict-and-religion/data/correlates-of-war-totals-by-group.csv), [government types](conflict-and-religion/data/government-types-by-year-v3.csv) · **Scripts:** `ideo.py`, `deaths.py`, `calc.py`, `ideo_plot3.py`; `tests.py` tries other codings
- **Sources:** Correlates of War, UCDP, Targeted Mass Killing dataset, V-Dem, Pew; Snyder, Rummel, Wheatcroft and others for older tolls.
- **Method:** deaths go to the government held responsible, not the place. Totals are divided by years in power, then scaled to 100%.
- **Weak points:**
  - Several tolls before 1946, and most famine tolls, come from Wikipedia summaries, not the original studies. Many ranges are wide, and some middle values are simply calculated from the low and high.
  - Fascist rule had 24 years in power, mostly World War II, so its yearly share is extreme. Its per-person rate is overstated because occupied peoples are not in its population.
  - Communist, fascist and monarchy lists were coded by hand. The world wars are split between governments by rough front-by-front percentages in `deaths.py`.
  - Judgement calls that change results: starting in 1900, not counting Imperial Japan as fascist (counting it moves fascist rule from 65% to about 75%), and counting the Soviet Union as Christian-majority until 1944.
  - Civilians killed in crossfire since 1989 are split half and half between the two sides.
  - Possible double counting of Soviet prisoners of war, who may be in both the battle and the deliberate killing figures, has not been ruled out.

## 7. Conflict, famine, camps and executions, 2016–2025

![Death rates by political system and largest religion, all causes, 2016 to 2025](conflict-and-religion/charts/political-systems-religions-all-deaths.png)

- **Data:** [by country](conflict-and-religion/data/political-systems-religions-all-deaths-data.csv), [added deaths with a source for each](conflict-and-religion/data/added-deaths-and-sources-2016-2025.csv), [custody deaths](conflict-and-religion/data/custody-deaths-documented.csv) · **Scripts:** `extra.py`, `all_plot.py`
- **Sources:** UCDP, V-Dem, Pew, Amnesty International, World Peace Foundation, UN bodies, Political Terror Scale, UNHCR, IDMC and others listed row by row. [Each source checked against its figure (Claude Opus 5.6)](conflict-and-religion/CHART-7-SOURCE-CHECK.md).
- **Method:** each country counts equally, whatever its population. Each sits in one political group, the type it held for most of the ten years. Muslim-majority countries form their own political group and are taken out of the others.
- **Weak points:**
  - First place depends on one figure, 100,000 deaths in the Central African Republic. The source writes "100,000+" because data are lacking, so it is a floor and not a count. Without it, Muslim-majority countries come first.
  - Many famine and prison totals were spread evenly by year or carried forward for this chart. Some low estimates are just half the best one. North Korea's camp figure is prisoners multiplied by one former guard's report.
  - Giving Muslim-majority countries their own political group means that group mixes democracies, monarchies and dictatorships.
  - Ukraine counts as "other authoritarian" because V-Dem rated it below democracy in 7 of the 10 years. Its deaths come mostly from Russia's invasion.
  - Somalia's 71,000 drought deaths are left out.

## 8. Deaths countries cause at home, 2016–2025

![Deaths caused at home by political system and religion](conflict-and-religion/charts/self-inflicted-deaths-2016-2025.png)

- **Data:** [by country](conflict-and-religion/data/self-inflicted-deaths-2016-2025-data.csv), [sources](conflict-and-religion/data/self-inflicted-deaths-2016-2025-sources.csv) · **Scripts:** `who.py`, `inflict.py`, `two_plot.py`
- **Sources:** as chart 7, plus the Syrian Observatory for Human Rights, ACLED, Airwars, New America and the Bureau of Investigative Journalism for foreign strikes.
- **Method:** chart 7's deaths, minus those caused by foreign governments.
- **Weak points:** the Central African Republic is 54% of the top group's average. Yemen's war famine is split half to Yemen and half to Saudi Arabia, which is an assumption. Foreign strikes in Syria, Iraq, Afghanistan, Somalia and Yemen are estimates.

## 9. Deaths inflicted on other countries, 2016–2025

![Deaths inflicted abroad by political system and religion](conflict-and-religion/charts/deaths-inflicted-on-other-countries-2016-2025.png)

- **Data:** [by country](conflict-and-religion/data/deaths-inflicted-on-other-countries-2016-2025-data.csv), [sources](conflict-and-religion/data/deaths-inflicted-on-other-countries-2016-2025-sources.csv) · **Scripts:** as chart 8
- **Method:** people killed outside a country's borders by its government's forces, per person in the country that caused the deaths. It does not judge who started a war or whether it was lawful.
- **Weak points:**
  - One country dominates most groups: Israel is 99% of the democracy average and Saudi Arabia 67% of the Muslim-majority one.
  - The assumed split of Yemen's famine decides which of those two groups ranks first.
  - Whole coalitions are counted for the leading country. Backing proxies abroad, such as Rwanda and the M23, is not counted.
  - 239,040 soldiers and fighters killed on another country's land or while attacking it, mostly Russians in Ukraine, are in neither chart 8 nor chart 9.

## 10. Peoples who lost the largest share to killing, 2016–2025

![Share and number of each people killed, 2016 to 2025](ethnic-groups/charts/peoples-killed-by-states-2016-2025-v2.png)

- **Data and sources:** [peoples killed](ethnic-groups/data/peoples-killed-by-states-2016-2025-v2-data.csv) · **Script:** `draw.py 1`
- **Method:** deaths divided by the size of that people, in that place, before the killing.
- **Weak points:**
  - This is a selection of 15 cases with both a death estimate and a population, not a ranking of all peoples. Kurds, Hazaras, Amhara, Oromo, Fulani, Baloch and others are missing.
  - The ranges overlap, so the order is uncertain. El Fasher runs from 2.3% to 23%.
  - The Black American (about 3,000) and Black Brazilian (about 48,000) totals are estimates made for this chart.
  - Gaza uses a household survey (75,200), so it differs from the UCDP figure in the other charts.
  - The population sizes used to work out each percentage were not saved in the data file. An auditor has to look them up again.
  - Several sources are news reports or Wikipedia pages, not the original studies.

## 11. Crime, police and prison by ethnic group, 2016–2025

![Crime, conviction, prison, police deaths and homicide victims by ethnic group in six countries](ethnic-groups/charts/justice-system-by-ethnicity-2016-2025.png)

- **Data:** [justice system](ethnic-groups/data/justice-system-by-ethnicity-2016-2025-data.csv) · **Script:** `draw.py 2`
- **Sources:** US Bureau of Justice Statistics, Mapping Police Violence, UK Ministry of Justice, Australian Bureau of Statistics and Institute of Criminology, New Zealand Ministry of Justice, Corrections and Police, Statistics Canada, Brazilian Forum on Public Security.
- **Weak points:**
  - **Nothing is adjusted for age, poverty, place or type of offense. Arrests and convictions also measure what police and courts do. This does not show that ethnicity causes crime.**
  - Years and definitions differ from cell to cell, so compare within a row only.
  - No conviction rate by ethnicity was found for four of the six countries.
  - Sources are named on the chart, but links for each cell were not saved, so this is one of the harder charts to audit.

## 12. Nobel Prizes and useful science, by politics and religion

> **Warning about the 44% fascist share.** In the row "Nobel science prizes, 1901–2025", fascist governments show 44% per person. That is **8 winners**: Schrödinger (1933), Spemann (1935), Debye (1936), Kuhn and Fermi (1938), Butenandt and Domagk (1939) and Hahn (1944). They were working in Nazi Germany or Fascist Italy in the year they won. That does not mean they supported fascism. Germany already had 31 science winners before the Nazis took power, and prizes often reward much older work. **The bar does not show that fascism helped science.**

![Nobel Prizes and useful science by political system and religion, per person](nobel-by-country/charts/nobel-and-useful-science-by-politics-and-religion.png)

- **Data:** [bars](nobel-by-country/data/nobel-and-useful-science-by-politics-and-religion-data.csv), [winners](nobel-by-country/data/nobel-and-useful-science-by-politics-and-religion-winners.csv), [countries](nobel-by-country/data/nobel-and-useful-science-by-politics-and-religion-countries.csv) · **Scripts:** `oa.py`, `core.py`, `hist.py`, `plot.py`
- **Sources:** Nobel Prize Outreach, OpenAlex, World Bank, Our World in Data, V-Dem, Pew, Shalev (2003).
- **Method:** each group's total divided by its population, then scaled so the bars add up to 100%.
- **Weak points:**
  - No source measures "useful" science. Top 1% cited research, income from inventions and patent applications stand in for it. Patents are the weakest.
  - Wealth matters a lot and is not controlled for (correlation 0.83 with top research per person).
  - Israel, Taiwan and Eswatini are each a whole group. Israel's 74% in one row rests on 4 winners.
  - Winners' own religion comes from secondary summaries of Shalev's book, not the book itself.
  - The table of winners lists the religion of the *country* of birth, not of the person.

## 13. Nobel Prizes and STEM, by gender and sexuality

The 2026 prizes are not in charts 12 or 13. They will be added in 2027.

Each measure is shown twice. **Actual** is the plain count or share. **Adjusted** allows for how many people are in each group, so it is never a head count.

![Nobel Prizes and STEM output by gender and sexuality, actual and adjusted for group size](nobel-by-gender-and-sexuality/charts/nobel-and-stem-by-gender-and-sexuality.png)

- **Data:** [bars](nobel-by-gender-and-sexuality/data/nobel-and-stem-by-gender-and-sexuality-data.csv), [documented winners, with evidence](nobel-by-gender-and-sexuality/data/nobel-and-stem-by-gender-and-sexuality-documented-winners.csv) · **Scripts:** `wiki.py`, `fam.py`, `fam2.py`, `count.py`, `plot.py`
- **Sources:** Nobel Prize Outreach, Wikidata, Wikipedia, Ipsos 2023, Elsevier 2024, Ioannidis and others 2023, WIPO, Statistics Canada ([how gender was asked and counted](https://recensement-new-prod.statcan.gc.ca/census-recensement/2021/ref/98-500/014/98-500-x2021014-eng.pdf)), [Bai, Chum and Liu](https://www.researchsquare.com/article/rs-8080057/v1) (table 2, Canadian workers), [Stats NZ](https://www.stats.govt.nz/reports/lgbtiq-population-of-aotearoa-new-zealand-2023/) (table 4.05), [Sansone and Carpenter 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7673532) (table 2), Fitch and Ruggles.
- **Weak points:**
  - **The trans and non-binary section covers Canada and New Zealand only. It is not a world figure.** In Canada about 99.7% of science and tech workers are men and women who are not trans, and 0.3% are trans or non-binary. The separate bars under that are the rate within each group, not shares of the workforce. Canada's figures are jobs and New Zealand's are degree subjects, so the two cannot be compared. New Zealand's rate is not adjusted for age, and for trade and diploma qualifications the gap goes the other way.
  - **"Non-binary" does not mean people who skipped the question.** In Canada it means people who wrote in a gender that is not only man or only woman. Blank or unclear answers (3.9%) were filled in by estimation. New Zealand publishes one group, trans and non-binary: people whose stated gender differs from their sex recorded at birth, including those who gave another gender.
  - **Two sets of actual counts are our own calculations**, group size times the rate in the source. Canada's cover employees aged 18 to 64, not students or self-employed people. The US ones count survey respondents aged 18 to 65 by current or most recent job, not all US workers. They are approximate, because the source's rates are weighted. People who answered "something else" are left out.
  - **The gender section is solid. The sexuality section is weak.** The lesbian bar is 5 winners and moves between 19% and 41% with survey rounding. Each gay, lesbian and bisexual science bar is one person.
  - The chart cannot show that gender or sexuality changes how people think or work. Women were kept out of universities, and gay people often had to hide.
  - "Straight" means a different-sex marriage, partner or family and nothing else documented. That count is too high, partly automatic, and may contain errors. Another 124 winners are unknown and left out.
- **About the named people:** 12 winners are listed as gay, lesbian or bisexual only because they said so, or because published letters, diaries or biographies document it. Labels for people who never used one are historians' readings, and two are marked as disputed. The entry for Jacinto Benavente rests on a Wikipedia article and is the least well sourced. Please quote a name only together with its evidence. If you are named here, or know an entry is wrong, open an issue and it can be corrected or removed.
- **"Asexual by action"** counts people whose biographies say they never married and record no partner, including people under religious vows. It describes a record, not an orientation, and says nothing about how anyone felt. A missing record is not proof. The [19 names, each with a source](nobel-by-gender-and-sexuality/data/asexual-by-action-winners.csv), are all winners who have died. Living winners are not listed or counted here. The source for Herbert Gasser only calls him a bachelor in the 1930s, so his entry is the weakest.

## 14. Who makes what the world needs

[![Trade map showing which countries run short of manufactured goods](trade-map/preview.png)](trade-map/)

- **Files:** [index.html](trade-map/index.html), [data.json](trade-map/data.json), [geo.json](trade-map/geo.json). To use it, run `python3 -m http.server` inside `trade-map` and open `http://localhost:8000`. GitHub shows the code, not the page.
- **Sources:** CEPII BACI January 2026 release (built on UN Comtrade), World Bank, OpenAlex, UNESCO via Our World in Data, Natural Earth.
- **Method:** exports against imports, averaged over 2022–2024. More than 5% either way counts as a surplus or shortfall.
- **Weak points:**
  - It covers trade only, not goods made and used at home. A shortfall is not a failure.
  - Hubs such as the Netherlands and Singapore pass on goods made elsewhere. Sanctioned oil may be mislabelled.
  - "Intellectuals" is a score made up for this map from research, patent income and student flows.
  - Against World Bank accounts for 174 countries, 145 landed in the same group and 6 pointed the opposite way.
  - The scripts that built `data.json` and `geo.json` were not saved, so this one cannot be rerun from here.

---

## Reuse

You may reuse the charts if you credit them (CC BY 4.0, or CC BY-SA 4.0 for charts 6 to 9 and 12) and the scripts under the MIT license. Source data stays under its owners' terms. See [LICENSE.md](LICENSE.md).
