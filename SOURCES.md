# Sources, licenses and what was withheld

Terms were checked on 23 December 2026. This is a plain reading of them, not legal advice. **If you reuse a file, follow the terms of the sources inside it, not only this page.**

## Main sources

| Source | Used in charts | Terms found | What is published here |
|---|---|---|---|
| [UCDP Georeferenced Event Dataset 26.1](https://ucdp.uu.se/downloads/) | 1–10 | CC BY 4.0 | Totals by country and conflict |
| [V-Dem](https://v-dem.net/data/the-v-dem-dataset/) v16 | 6–9, 12 | CC BY-SA 4.0 | Government types and average torture ratings |
| [Pew Research Center](https://www.pewresearch.org/terms-and-conditions/) | 1–9, 12 | Attribution and a disclaimer; no full reproduction | One share or label per country, not Pew's full tables |
| [Correlates of War](https://correlatesofwar.org/data-sets/), including the World Religion Project | 5, 6, 12 | **No redistribution without written permission; no commercial use** | Group totals and labels only |
| [Targeted Mass Killing dataset](https://politicsir.cass.anu.edu.au/about-targeted-mass-killing-dataset) | 6 | No license found | Group totals and labels only |
| [Political Terror Scale 2026](https://www.politicalterrorscale.org/Data/Download.html) | 7, 8 | No license found for the data (its codebook is CC BY-NC 4.0) | Group averages on the charts only |
| [UNHCR Refugee Population Statistics Database](https://www.unhcr.org/terms-use-datasets) | 7, 8 | CC BY 4.0, except third-party data | Group averages on the charts only |
| [IDMC](https://www.internal-displacement.org/) | 7, 8 | Terms could not be read | Group averages on the charts only |
| [Nobel Prize API](https://www.nobelprize.org/about/developer-zone-2/) | 12, 13 | CC0 | Winners table |
| [OpenAlex](https://openalex.org) | 12, 14 | CC0 | Counts by country |
| [World Bank](https://data.worldbank.org) | 5, 12, 14 | CC BY 4.0 | Values by country |
| [CEPII BACI](https://www.cepii.fr/DATA_DOWNLOAD/baci/doc/baci_webpage.html) | 14 | Etalab Open Licence 2.0 | Totals by country and category |
| [UNESCO via Our World in Data](https://ourworldindata.org/grapher/share-of-students-from-abroad) | 14 | UNESCO's own terms apply | Student shares by country |
| [Natural Earth](https://www.naturalearthdata.com) | 1, 4, 14 | Public domain | Outlines |

Single figures quoted from reports, such as Amnesty International's yearly counts or an ACLED total, are cited row by row in the `-sources.csv` files. The reports and datasets themselves are not copied here.

Pew Research Center bears no responsibility for the analyses or interpretations of its data presented here. None of the sources has reviewed or endorsed this project.

## Withheld on purpose

| File | Removed | Why | Where to get it |
|---|---|---|---|
| `deaths-by-government-events-v3.csv` | Low, best and high for 609 rows, marked `withheld` | Correlates of War terms; no license found for Targeted Mass Killing | Links above |
| `country-religion-by-year.csv` | Share for World Religion Project years; second-largest group for all years | Correlates of War and Pew terms | Links above |
| `christian-denominations-data.csv`, and that chart's SVG hover text | Catholic, Protestant and Orthodox percentages | Would reproduce most of a Pew table | Pew, *Global Christianity* (2011) |
| `political-systems-religions-all-deaths-data.csv` | `political_terror_1_to_5` and `displaced_pct_of_population` | Terms unclear | Political Terror Scale, UNHCR, IDMC |
| `deaths.py`, `chr_data.py` | Two tables typed into the code | As above | See [REPRODUCE.md](REPRODUCE.md) |
| Chart 13 | Names counted as "asexual by action" | Privacy: a missing record is not evidence about a person | Not available |

The charts were drawn from the full data, so they still include the withheld figures in their totals.

## Reusing this repository

Charts and text can be reused with credit, and scripts are under the MIT license. Charts 6 to 9 and 12 are built on V-Dem data, so they are CC BY-SA 4.0; the other charts are CC BY 4.0. [LICENSE.md](LICENSE.md) has the full terms.

Data files stay under their sources' terms. Files containing V-Dem data (`government-types-by-year-v3.csv` and the by-country tables for charts 7, 8, 9 and 12) are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), as V-Dem requires.
