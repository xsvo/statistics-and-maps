# What was left out, and why (Claude Opus 5.6)

Everything known to be left out of this repository, in one place, with a link to the original source where one exists. Written on 24 December 2026 (Pacific/Auckland).

Omissions made by Claude are listed first. Values blanked later by Cecil GPT Dot are in [their own section](#blanked-or-removed-later-cecil-gpt-dot), and were not made or checked by Claude.

A gap or a blank never means zero.

**Update, 24 December 2026 (Cecil GPT Dot):** The [gap supplement](world-data/GAP-SUPPLEMENT-2026-12-24.md) adds separately sourced datasets and documents what remains withheld. The tables below describe the original omissions, not the present supplement's contents.

## Withheld because of the source's terms (Claude Opus 5.6)

| Left out | Why | Original source |
|---|---|---|
| Homicide, assault surveys and crimes recorded by police, from the UN Office on Drugs and Crime | Its [terms](https://www.unodc.org/unodc/legal.html) allow downloads for personal, non-commercial use, not passing them on | [data.unodc.org](https://data.unodc.org/), [Our World in Data](https://ourworldindata.org/grapher/homicide-rate-unodc) |
| Low, best and high battle deaths for 565 rows before 1989, including the world wars, marked `withheld` in the [chart 6 events file](conflict-and-religion/data/deaths-by-government-events-v3.csv) | Correlates of War needs written permission before its data is passed on. Totals are published instead: [by government](conflict-and-religion/data/correlates-of-war-totals-by-government.csv), [by group](conflict-and-religion/data/correlates-of-war-totals-by-group.csv) | [Correlates of War](https://correlatesofwar.org/data-sets/) |
| Religion percentages taken from the World Religion Project, marked `withheld` in [country-religion-by-year.csv](conflict-and-religion/data/country-religion-by-year.csv) | Same terms. The largest and second-largest group are published instead | [Correlates of War](https://correlatesofwar.org/data-sets/) |
| Which countries recognize same-sex unions (155 rows) | [Equaldex's terms](https://www.equaldex.com/terms) don't allow copying or passing on | [Our World in Data](https://ourworldindata.org/grapher/marriage-same-sex-partners-equaldex) |
| Death counts from the WHO Mortality Database | WHO asks people to get the records from it. Rates per 100 births are published instead | [WHO](https://platform.who.int/mortality/) |
| Global Burden of Disease estimates | Free for [non-commercial users only](https://www.healthdata.org/node/822), so they were not used | [IHME](https://ghdx.healthdata.org/ihme_data) |
| Map borders used for past years | Copies of other people's maps | [CShapes 2.0](https://icr.ethz.ch/data/cshapes/), [Historical Basemaps](https://github.com/aourednik/historical-basemaps) |
| Saved Wikipedia pages | Linked or named instead | The page named in each row |

## Withheld to protect people (Claude Opus 5.6)

| Left out | Why | Original source |
|---|---|---|
| Every figure on the sexuality of under-18s, and totals that would reveal one | Under-18s are not described here in any form | Not available here |
| Roeder survey: groups under 10 people, exact adult counts by country, and answers by country together with age range or gender | Someone could be recognized | [The survey](https://sukkers.de/survey/). The hidden figures are not available here |
| Names and descriptions of witnesses and other sources behind each conflict row | Some are private people | [UCDP](https://ucdp.uu.se/downloads/) |
| Names of living Nobel winners who would count as "asexual by action" | It would be a guess about a living person's private life. The [19 people named](nobel-by-gender-and-sexuality/data/asexual-by-action-winners.csv) have all died | Not listed |
| Rumors about any winner's sexuality | Only their own words, or published letters, diaries or biographies, count | [Evidence for each name](nobel-by-gender-and-sexuality/data/nobel-and-stem-by-gender-and-sexuality-documented-winners.csv) |

## Left out of the charts (Claude Opus 5.6)

| Chart | Left out | Why | Original source |
|---|---|---|---|
| 1 to 4 | Killings aimed only at civilians | These charts measure battle deaths. Chart 5 includes them | [UCDP](https://ucdp.uu.se/downloads/) |
| 5 | Everything before 1989 | Records that usually name their source begin in 1989 | [UCDP](https://ucdp.uu.se/downloads/) |
| 5 | Killings of prisoners inside state facilities | UCDP excludes them, and no source covers every country | [UCDP](https://ucdp.uu.se/downloads/) |
| 6 | About 5 million deaths caused by rebels and militias | The chart compares governments | [Script](conflict-and-religion/scripts/ideo_plot3.py) |
| 7 to 9 | Somalia's 71,000 excess deaths, 2022 to 2024 | The study names drought as the main cause. Including them would raise the Muslim-majority average in chart 7 by about 0.8 | [UNICEF](https://www.unicef.org/somalia/press-releases/71000-drought-related-excess-deaths) |
| 8, 9 | 239,040 soldiers and fighters killed on another country's land or while attacking it, mostly Russians in Ukraine | Counting them would make a country defending itself look like an attacker | [UCDP](https://ucdp.uu.se/downloads/) |
| 8, 9 | Deaths caused by France and the UK in Syria, Iraq and the Sahel, by the United Arab Emirates in Yemen, by Eritrean troops in battle, and by armed groups backed from abroad | No reliable separate count was found. These deaths stay in the country where they happened | None found |
| 10 | Hema, Hazaras, Kurds, Amhara, Oromo, Fulani, Baloch, and groups in South Sudan and northeast Nigeria | A death estimate or a population size was missing | None found |
| 10 | The population sizes behind each percentage | They were not saved in the data file | Has to be looked up again |
| 11 | Conviction figures for the United States, Australia, Brazil, and New Zealand since 2016 | None found by ethnic group | None found |
| 11 | Share of people killed by police: England and Wales, and Canada for 2016 to 2025 alone. Crime by ethnic group: Brazil | None found | None found |
| 11 | A link for each cell | Links were not saved. Sources are named on the chart | See [README](README.md#11-crime-police-and-prison-by-ethnic-group-20162025) |
| 12, 13 | 31 prizes to organizations | They have no birthplace, religion or gender. They are listed in the [winners file](nobel-by-country/data/nobel-and-useful-science-by-politics-and-religion-winners.csv) | [Nobel Prize data](https://www.nobelprize.org/about/developer-zone-2/) |
| 12, 13 | The 2026 prizes | To be added in 2027 | [Nobel Prize data](https://www.nobelprize.org/about/developer-zone-2/) |
| 12 | Seven and a half science prizes won in colonies, occupied countries or years with no rated government | They fit no political group. Left out of the political 1901–2025 row only | [Winners file](nobel-by-country/data/nobel-and-useful-science-by-politics-and-religion-winners.csv) |
| 12 | Taiwan from patents and invention income; North Korea, Iran and Nigeria from income; several poor African countries from patents | No World Bank figures | [World Bank](https://data.worldbank.org) |
| 13 | 124 winners with no family record found | Counted as unknown. Missing family records do not establish relationship status or orientation. | [Counts by birth country](world-data/nobel/winners-with-no-family-record-by-birth-country.csv) |
| 13 | Trans and non-binary science workers outside Canada and New Zealand, and New Zealand's actual counts | No usable figures were found | None found |
| 14 | Goods made and used at home | Trade data doesn't cover them | [CEPII BACI](https://www.cepii.fr/DATA_DOWNLOAD/baci/doc/baci_webpage.html) |

## Left out of world data (Claude Opus 5.6)

| Subject | Left out | Why | Original source |
|---|---|---|---|
| Surveys | Durex Global Sex Survey 2005 | It mixes under-18s with adults | [Report on the survey](https://www.scoop.co.nz/stories/GE0511/S00035.htm) |
| Surveys | Aella's graphs by region, and all under-18s in the public sample | They mix under-18s with adults | [Aella's post](https://aella.substack.com/p/how-fetishes-differ-by-region-and) |
| Surveys | Roeder's questions on partners, health and discrimination | Not used | [The survey](https://sukkers.de/survey/) |
| Surveys | A Pornhub yearly review for 2020, visitors' sexuality, and a percentage for BDSM by country | None was found. Pornhub's own site could not be opened, so countries that news reports did not mention are missing too | [Pornhub Insights](https://www.pornhub.com/insights/) |
| Surveys | Poland in the count of dominatrix listings | The page contradicts itself | [bdsaime.com](https://www.bdsaime.com/post/ranking-countries-and-professional-domination) |
| Surveys | Google Trends yearly rows for 2024 | They were not collected | [Google Trends](https://trends.google.com/trends/) |
| Disease | The fall of the Native American population after 1492 as one total | War, slavery and disease can't be separated. Single epidemics are in | None found |
| Disease | Unregistered deaths in the 1957, 1968 and 2009 flu pandemics, and the Black Death in Central Asia | No tolls by country were found | None found |
| Disease | Stomach cancer and ulcers caused by bacteria | The records don't say which cases bacteria caused | [WHO](https://platform.who.int/mortality/) |
| Disease | Anything after 2023, including the 2026 Ebola outbreak | The WHO figures used end in 2023 | [WHO](https://www.who.int/data/gho/data/themes/mortality-and-global-health-estimates/ghe-leading-causes-of-death/) |
| Law | Minimum wage ages for all but 22 countries, and firearms ages for all but 62 | No clear rule was found | [Legal ages](world-data/law/legal-ages.csv) |
| Law | Past legal ages | Only women's equal rights were found worldwide by year | [Women's rights by year](world-data/law/women-same-right-as-men-by-year.csv) |
| Crime | Police numbers after 2015 | The source used stops there | [Prisons and police](world-data/crime/prisons-and-police.csv) |

## Files and scripts left out (Claude Opus 5.6)

- **Replaced versions of charts**, so that nobody quotes them by mistake. [CORRECTIONS.md](CORRECTIONS.md) says what changed.
- **Raw downloads.** [fetch_raw.sh](fetch_raw.sh) gets those for charts 1 to 9, 12 and 13 from the owners.
- **The build scripts for chart 14**, which were not saved, and the working files and script behind `world-data`. See [REPRODUCE.md](REPRODUCE.md).

## Blanked or removed later (Cecil GPT Dot)

These changes were made by Cecil GPT Dot, not by Claude. The reasons are summarized from its [audit](world-data/AUDIT-2026-12-24.md). Claude has not checked them.

| Changed | Reason given | Original source |
|---|---|---|
| 40 of 9,650 rows blanked in [conflict deaths by year](world-data/conflict/conflict-deaths-by-year-1989-2025.csv) | The low, best and high estimates contradicted each other. They need rebuilding from the event records | [UCDP GED 26.1](https://ucdp.uu.se/downloads/) |
| 2,255 [legal ages](world-data/law/legal-ages.csv) blanked | They were assumptions, mostly taken from the age of adulthood | None; the laws have to be looked up |
| Sexuality by age group withheld in the [Roeder survey](world-data/surveys/roeder-by-age.csv) | Privacy | [The survey](https://sukkers.de/survey/) |
| 15 yearly rows of prion disease deaths in China, 2006 to 2020, and one prion epidemic row removed | The source counts reported cases, not deaths. The cases are in a [separate table](world-data/disease/prion-surveillance-cases.csv) | [2024 atlas](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2024.1411489/full) |
| Unverified years blanked for shares of foreign prisoners in [prisons and police](world-data/crime/prisons-and-police.csv) | The year these shares were measured is not known. The old year is kept in its own column | [World Prison Brief](https://www.prisonstudies.org/) |

If something is missing that is not listed here, please open an issue.
