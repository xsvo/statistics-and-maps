# World data by country and year

Data collected on 23 December 2026, after the 14 charts. The original collection has no charts here. Most files are CSV; the supplement also includes modern GeoJSON geometry, and `code` is usually the three-letter country code; historical England and England and Wales use separate local identifiers. Terms for each source are in [SOURCES.md](../SOURCES.md#world-data).

Claude, an AI system, collected and combined these figures. Cecil GPT Dot conducted a targeted audit; the rest has not been certified. If you find a mistake, please open an issue and name the file, the row and a source.

## Cited corrections and additions (Cecil GPT Dot)

- [Audit and source notes](AUDIT-2026-12-24.md) · [source catalogue for missing statistics](source-catalogue.csv) · [correction history](../CORRECTIONS.md).
- New data: [prion surveillance cases, not deaths](disease/prion-surveillance-cases.csv), [NZ victimisation benchmarks](crime/nz-victimisation-benchmarks.csv), and [NZ census LGBTIQ+ benchmark](surveys/nz-census-lgbtiq-benchmark.csv).
- Forty suspect conflict estimates are blank pending a source rebuild. A blank is not zero. Ten-year tolls are tagged by accounting view and must not be summed across views.
- Original compilation: **(Claude Opus 5.6)**. Corrections, annotations and new measures: **(Cecil GPT Dot)**. Modified tables tag rows where practical; original CSVs without an attribution column remain (Claude Opus 5.6). Attribution is not a source citation.

## What was left out (Claude Opus 5.6)

Missing figures, the reasons and the original sources are in [one list](../OMISSIONS.md).

## Additional datasets — 24 December 2026 (Cecil GPT Dot)

[Data gap supplement and reuse notes](GAP-SUPPLEMENT-2026-12-24.md): homicide, police-recorded crime, youth survey aggregates, official laws and mortality, census religion, Nobel awards, modern borders, and drought mortality. These are separate from the original charts.

## Read this first

- **None of these files show what causes what.**
- **The surveys describe the people who answered, not whole countries.** Pornhub counts visits and Google Trends counts searches.
- **Don't add up disease deaths.** Some diseases are also counted inside a wider group, such as cholera inside diarrheal diseases.
- The legacy data cannot be fully regenerated because their working inputs were not published. Cited corrections do not certify unreviewed rows.
- Look for the columns called `kind`, `kind_of_figure` or `note`. They mark figures that are assumed, estimated or weak.

## Crime and prisons

| File | What is in it | Watch out for |
|---|---|---|
| [prisons-and-police.csv](crime/prisons-and-police.csv) | Prisoners, foreign prisoners, people awaiting trial, police officers | Years differ by measure. Unverified foreign-prisoner dates are blank; police numbers stop in 2015 |
| [ethnic-groups-in-more-countries.csv](crime/ethnic-groups-in-more-countries.csv) | One figure each for Ireland, India, South Africa, Mexico, Denmark, Singapore and Israel, with links | The figures measure different things, so don't compare the countries |

## Births

| File | What is in it | Watch out for |
|---|---|---|
| [birth-rate-by-year.csv](births/birth-rate-by-year.csv) | Births per 1,000 people, from 1541 for England | Early registers often missed births |
| [children-per-woman.csv](births/children-per-woman.csv) | Children per woman since 1800 | Only the years where the line bends are listed. A straight line between them is within 0.03 of the source. Many values before 1950 are rough |
| [assumed-world-birth-rate-before-records.csv](births/assumed-world-birth-rate-before-records.csv) | World birth rate from 4000 BC to 1949 | Assumed, not measured |

## Disease

| File | What is in it | Watch out for |
|---|---|---|
| [disease-deaths-by-country-and-year.csv](disease/disease-deaths-by-country-and-year.csv) | Deaths from 65 diseases or groups, and deaths per 100 births, up to 2023 | Death counts are blank for the WHO Mortality Database (see [SOURCES.md](../SOURCES.md#left-out-of-world-data)). Global Health Estimates cover 2000, 2010, 2015 and 2019 to 2023 only. Deaths per 100 births are not a risk or comparable mortality rate |
| [epidemics.csv](disease/epidemics.csv) | 150 epidemic tolls by country, from 430 BC | Historians disagree about many of them |
| [births-used.csv](disease/births-used.csv) | The births each rate was divided by | Before 1950 most are worked out from population and an assumed birth rate |

How the figures were made:

- **Hepatitis B and C** were found only for six world regions in 2022. They are split over countries, and carried to other years, by deaths from liver cancer and cirrhosis.
- **Cryptococcal meningitis** was found for eight regions in 2020 and is split by HIV deaths.
- **Other fungal deaths** apply one worldwide share of deaths to a country's case rate.
- **Epidemic tolls** are spread evenly over their years, and over their countries by population. Some start from a share of the people who died.
- **West Germany's records** stand for all of Germany before reunification. Records of Czechoslovakia and Yugoslavia are split by births.

## Law

| File | What is in it | Watch out for |
|---|---|---|
| [legal-ages.csv](law/legal-ages.csv) | Legal ages for 27 rights, for men and women | Previous assumption-only ages are blank. Do not infer laws from the age of adulthood. Many ages come from Wikipedia and may be out of date. Child labor laws are from 2016 and EU ages from 2017 |
| [women-same-right-as-men-by-year.csv](law/women-same-right-as-men-by-year.csv) | Legal milestones; coverage exclusions are annotated where verified | Voting from 1893, the rest from 1970. Law on paper, not daily life |

Ages are listed as the law states them, without any view on what they should be.

## Surveys, searches and porn-site figures

| File | What is in it | Watch out for |
|---|---|---|
| [roeder-adults-by-country.csv](surveys/roeder-adults-by-country.csv), [total](surveys/roeder-adults-total.csv), [by age](surveys/roeder-by-age.csv) | Anonymous online survey hosted in Germany, created by Marik Roeder: 18,308 answers, 11,775 from adults | People chose to take part. Age-by-orientation values are withheld for disclosure control; age bands are as published and overlap at age 25. Do not combine rounded counts to infer suppressed values. |
| [aella-by-age-politics-and-sexuality.csv](surveys/aella-by-age-politics-and-sexuality.csv), [by sex](surveys/aella-by-sex-and-sexuality.csv) | Totals from Aella's Big Kink Survey, public sample, adults 18 to 32 | The sample was rebalanced and has noise added, so it does not show who follows Aella |
| [pornhub-insights-as-reported.csv](surveys/pornhub-insights-as-reported.csv) | Pornhub's own yearly figures, 2014 to 2026 | Copied from news reports and one public copy of a review, not from Pornhub. We did not keep a link for each figure. Pornhub guesses gender and age, and nobody outside can check it |
| [google-trends-by-country.csv](surveys/google-trends-by-country.csv) | Search interest for six terms, 100 = highest country | Searches, not people. The yearly values are relative to their own comparison, not a search-volume time series. Query metadata is incomplete. The searchers’ ages are unknown. 2024 yearly rows are unavailable |
| [other-surveys-and-counts.csv](surveys/other-surveys-and-counts.csv) | International Sex Survey, four national surveys on BDSM, and a blog's count of dominatrix listings | Questions differ. ISS rows separate full sample from valid PPCS-6 answers and show the source-reported interval; voluntary responses are not national prevalence |
| [ipsos-2023-sexuality-by-country.csv](surveys/ipsos-2023-sexuality-by-country.csv) | Sexuality in 30 countries | Ages 16 to 74 in most countries. In 12 countries the sample was more urban and better educated than average |

The supplement adds already-published broad school-age aggregates, not strictly under-18 estimates or Roeder's suppressed orientation figures.

## Politics, trade and conflict

| File | What is in it | Watch out for |
|---|---|---|
| [democracy-by-year.csv](politics/democracy-by-year.csv) | V-Dem electoral democracy index for 2015 to 2025, transformed as 100 × (1 minus electoral democracy), rounded | CC BY-SA 4.0 |
| [trade-by-year.csv](trade-and-industry/trade-by-year.csv) | Exports and imports since 1962 | World Bank figures. Chart 14 uses CEPII instead, so totals differ |
| [economy-by-year.csv](trade-and-industry/economy-by-year.csv) | Farming, industry and services, resource income, change in food production | Rounded to whole percents |
| [main-exports-2022-2024.csv](trade-and-industry/main-exports-2022-2024.csv) | Up to three main exports per country | Only goods that make up at least 4% of exports |
| [famines-since-1962.csv](trade-and-industry/famines-since-1962.csv) | Famine years by country | Mixed historical entries; verified modern rows separate IPC famine, risk and household Catastrophe |
| [conflict-deaths-by-year-1989-2025.csv](conflict/conflict-deaths-by-year-1989-2025.csv) | The rows of chart 5, split by year | 40 invalid rows are withheld from numeric aggregation; published totals need a separate rebuild |
| [ten-year-tolls-spread-over-years.csv](conflict/ten-year-tolls-spread-over-years.csv) | How the 2016–2025 tolls in charts 7 to 9 fall on each year | Accounting views overlap. Non-UCDP annual allocations are modelled, not observed |
| [winners-with-no-family-record-by-birth-country.csv](nobel/winners-with-no-family-record-by-birth-country.csv) | The 124 "unknown" Nobel winners in chart 13, as counts | A family record was not found. This does not establish marital status or orientation |
