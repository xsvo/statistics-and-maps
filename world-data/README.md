# World data by country and year

Data collected on 23 December 2026, after the 14 charts. It has no charts here yet. All files are CSV, and `code` is the three-letter country code. Terms for each source are in [SOURCES.md](../SOURCES.md#world-data).

Claude, an AI system, collected and combined these figures. Nobody independent has reviewed them. If you find a mistake, please open an issue and name the file, the row and a source.

## Read this first

- **None of these files show what causes what.**
- **The surveys describe the people who answered, not whole countries.** Pornhub counts visits and Google Trends counts searches.
- **Don't add up disease deaths.** Some diseases are also counted inside a wider group, such as cholera inside diarrheal diseases.
- The files can be checked against their sources but not rerun, because the script that wrote them reads working files that are not published.
- Look for the columns called `kind`, `kind_of_figure` or `note`. They mark figures that are assumed, estimated or weak.

## Crime and prisons

| File | What is in it | Watch out for |
|---|---|---|
| [prisons-and-police.csv](crime/prisons-and-police.csv) | Prisoners, foreign prisoners, people awaiting trial, police officers | Years differ by country. Police numbers stop in 2015 |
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
| [disease-deaths-by-country-and-year.csv](disease/disease-deaths-by-country-and-year.csv) | Deaths from 65 diseases or groups, and deaths per 100 births, up to 2023 | Death counts are blank for the WHO Mortality Database (see [SOURCES.md](../SOURCES.md#left-out-of-world-data)). Global Health Estimates cover 2000, 2010, 2015 and 2019 to 2023 only |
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
| [legal-ages.csv](law/legal-ages.csv) | Legal ages for 27 rights, for men and women | About half are `assumed`, mostly from the age of adulthood. Nightclubs use the alcohol age and flying uses 17. Many ages come from Wikipedia and may be out of date. Child labor laws are from 2016 and EU ages from 2017 |
| [women-same-right-as-men-by-year.csv](law/women-same-right-as-men-by-year.csv) | The years in which the law gave women the same right | Voting from 1893, the rest from 1970. Law on paper, not daily life |

Ages are listed as the law states them, without any view on what they should be.

## Surveys, searches and porn-site figures

| File | What is in it | Watch out for |
|---|---|---|
| [roeder-adults-by-country.csv](surveys/roeder-adults-by-country.csv), [total](surveys/roeder-adults-total.csv), [by age](surveys/roeder-by-age.csv) | Anonymous online survey hosted in Germany, created by Marik Roeder: 18,308 answers, 11,775 from adults | People chose to take part. Groups under 10 are hidden, and adult answers per country are rounded to 10 |
| [aella-by-age-politics-and-sexuality.csv](surveys/aella-by-age-politics-and-sexuality.csv), [by sex](surveys/aella-by-sex-and-sexuality.csv) | Totals from Aella's Big Kink Survey, public sample, adults 18 to 32 | The sample was rebalanced and has noise added, so it does not show who follows Aella |
| [pornhub-insights-as-reported.csv](surveys/pornhub-insights-as-reported.csv) | Pornhub's own yearly figures, 2014 to 2026 | Copied from news reports and one public copy of a review, not from Pornhub. We did not keep a link for each figure. Pornhub guesses gender and age, and nobody outside can check it |
| [google-trends-by-country.csv](surveys/google-trends-by-country.csv) | Search interest for six terms, 100 = highest country | Searches, not people. The searchers' ages are unknown. 2024 is missing from the yearly rows |
| [other-surveys-and-counts.csv](surveys/other-surveys-and-counts.csv) | International Sex Survey, four national surveys on BDSM, and a blog's count of dominatrix listings | The four surveys asked different questions. Some countries had few answers: Algeria had 24 |
| [ipsos-2023-sexuality-by-country.csv](surveys/ipsos-2023-sexuality-by-country.csv) | Sexuality in 30 countries | Ages 16 to 74 in most countries. In 12 countries the sample was more urban and better educated than average |

**No file here gives sexuality figures for under-18s on their own.** In the Roeder survey they appear only as a number of answers.

## Politics, trade and conflict

| File | What is in it | Watch out for |
|---|---|---|
| [democracy-by-year.csv](politics/democracy-by-year.csv) | V-Dem electoral democracy index for 2015 to 2025, turned around so that 100 is most authoritarian | CC BY-SA 4.0 |
| [trade-by-year.csv](trade-and-industry/trade-by-year.csv) | Exports and imports since 1962 | World Bank figures. Chart 14 uses CEPII instead, so totals differ |
| [economy-by-year.csv](trade-and-industry/economy-by-year.csv) | Farming, industry and services, resource income, change in food production | Rounded to whole percents |
| [main-exports-2022-2024.csv](trade-and-industry/main-exports-2022-2024.csv) | Up to three main exports per country | Only goods that make up at least 4% of exports |
| [famines-since-1962.csv](trade-and-industry/famines-since-1962.csv) | Famine years by country | From Wikipedia's list |
| [conflict-deaths-by-year-1989-2025.csv](conflict/conflict-deaths-by-year-1989-2025.csv) | The rows of chart 5, split by year | The years add up exactly to the published rows |
| [ten-year-tolls-spread-over-years.csv](conflict/ten-year-tolls-spread-over-years.csv) | How the 2016–2025 tolls in charts 7 to 9 fall on each year | Tolls that are not from UCDP are spread evenly over their period, which is our assumption |
| [winners-with-no-family-record-by-birth-country.csv](nobel/winners-with-no-family-record-by-birth-country.csv) | The 124 "unknown" Nobel winners in chart 13, as counts | It means our search found nothing. Many are probably married |
