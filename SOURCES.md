# Sources, licenses and what was withheld

Terms were checked on 23 December 2026. This is a plain reading of them, not legal advice. **If you reuse a file, follow the terms of the sources inside it, not only this page.**

## Main sources

| Source | Used in charts | Terms found | What is published here |
|---|---|---|---|
| [UCDP Georeferenced Event Dataset 26.1](https://ucdp.uu.se/downloads/) | 1–10 | CC BY 4.0 | Totals by country and conflict |
| [V-Dem](https://v-dem.net/data/the-v-dem-dataset/) v16 | 6–9, 12 | CC BY-SA 4.0 | Government types and average torture ratings |
| [Pew Research Center](https://www.pewresearch.org/terms-and-conditions/) | 1–9, 12 | Attribution and a disclaimer; no full reproduction | Shares and labels used in the charts, not full tables |
| [Correlates of War](https://correlatesofwar.org/data-sets/), including the World Religion Project | 5, 6, 12 | **No redistribution without written permission; no commercial use** | Totals and labels only |
| [Targeted Mass Killing dataset](https://politicsir.cass.anu.edu.au/about-targeted-mass-killing-dataset) | 6 | No license found | 44 figures used in chart 6 |
| [Political Terror Scale 2026](https://www.politicalterrorscale.org/Data/Download.html) | 7, 8 | No license found for the data (its codebook is CC BY-NC 4.0) | Ten-year averages by country |
| [UNHCR Refugee Population Statistics Database](https://www.unhcr.org/terms-use-datasets) | 7, 8 | CC BY 4.0, except third-party data | Ten-year averages by country |
| [IDMC](https://www.internal-displacement.org/) | 7, 8 | Its own terms page could not be read; the World Bank publishes its country totals under CC BY 4.0 | Ten-year averages by country, combined with UNHCR |
| [Nobel Prize API](https://www.nobelprize.org/about/developer-zone-2/) | 12, 13 | CC0 | Winners table |
| [OpenAlex](https://openalex.org) | 12, 14 | CC0 | Counts by country |
| [World Bank](https://data.worldbank.org) | 5, 12, 14 | CC BY 4.0 | Values by country |
| [CEPII BACI](https://www.cepii.fr/DATA_DOWNLOAD/baci/doc/baci_webpage.html) | 14 | Etalab Open Licence 2.0 | Totals by country and category |
| [UNESCO via Our World in Data](https://ourworldindata.org/grapher/share-of-students-from-abroad) | 14 | UNESCO's own terms apply | Student shares by country |
| [Stats NZ](https://www.stats.govt.nz/reports/lgbtiq-population-of-aotearoa-new-zealand-2023/), LGBTIQ+ population of Aotearoa New Zealand: 2023 | 13 | [CC BY 4.0](https://www.stats.govt.nz/copyright-and-terms-of-use/) | Two shares added up from table 4.05 |
| [Bai, Chum and Liu](https://www.researchsquare.com/article/rs-8080057/v1), Beyond the Gender Binary (preprint) | 13 | CC BY 4.0 | Workers by group, worked out from table 2 |
| [Sansone and Carpenter 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7673532), Turing's children | 13 | CC BY 4.0 | Rates from table 2, and counts worked out from it |
| [Natural Earth](https://www.naturalearthdata.com) | 1, 4, 14 | Public domain | Outlines |

Single figures quoted from reports, such as Amnesty International's yearly counts or an ACLED total, are cited row by row in the `-sources.csv` files. The reports and datasets themselves are not copied here.

Pew Research Center bears no responsibility for the analyses or interpretations of its data presented here. None of the sources has reviewed or endorsed this project.

## Withheld on purpose

Only two sets of figures are still withheld, both from the Correlates of War project. Its terms say users agree "not to distribute the dataset to any third party without written permission", and to ask before any other posting of the data. Those terms are agreed to on download, so they apply even though a chart made from the data is a new work.

| File | Removed | Published instead | Where to get it |
|---|---|---|---|
| `deaths-by-government-events-v3.csv` | Low, best and high for 565 rows of battle deaths before 1989, including the world wars, marked `withheld` | Our totals: [by government](conflict-and-religion/data/correlates-of-war-totals-by-government.csv) and [by group and period](conflict-and-religion/data/correlates-of-war-totals-by-group.csv) | [Correlates of War](https://correlatesofwar.org/data-sets/); `fetch_raw.sh` downloads it |
| `country-religion-by-year.csv` | Both shares for years taken from the World Religion Project, marked `withheld` | The largest and second-largest group for each year | Same |

The charts were drawn from the full data, so they still include these figures in their totals.

Names of living Nobel winners are not listed under "asexual by action".

### Released on 23 December 2026, after a second look at the terms

| Figures | Basis |
|---|---|
| Targeted Mass Killing, 44 rows of the events file and `tmk-values.csv` | Its [page](https://politicsir.cass.anu.edu.au/about-targeted-mass-killing-dataset) asks for a citation and sets no other limit that we found. No license is stated. These are 44 figures taken or combined from it, not the dataset. Cite Butcher and others (2020), "Introducing the Targeted Mass Killing Data Set for the Study and Forecasting of Mass Atrocities", *Journal of Conflict Resolution* 64(7–8). |
| Catholic, Protestant and Orthodox percentages, and Pew's second-largest groups | Pew [allows](https://www.pewresearch.org/using-center-content/) brief excerpts and analysis of its data with attribution and the disclaimer above. Its full reports and datasets are not copied here. Source: "Global Christianity", Pew Research Center, Washington, D.C. (December 2011). |
| Displaced people as a share of population | The World Bank publishes the same UNHCR and IDMC country totals under [CC BY 4.0](https://data.worldbank.org/indicator/SM.POP.IDPC). |
| Political Terror Scale, ten-year averages | Averages calculated here, not the yearly scores. The project asks for a citation and states no license for the data. Cite Gibney and others (2026), *The Political Terror Scale 1976–2025*. |

If you own one of these sources and want something changed, please open an issue.

## Reusing this repository

Charts and text can be reused with credit, and scripts are under the MIT license. Charts 6 to 9 and 12 are built on V-Dem data, so they are CC BY-SA 4.0; the other charts are CC BY 4.0. [LICENSE.md](LICENSE.md) has the full terms.

Data files stay under their sources' terms. Files containing V-Dem data (`government-types-by-year-v3.csv` and the by-country tables for charts 7, 8, 9 and 12) are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), as V-Dem requires.
