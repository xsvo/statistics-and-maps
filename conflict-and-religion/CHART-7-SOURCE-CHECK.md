# Source check for chart 7, 30 December 2026 (Claude Opus 5.6)

Each source behind the [chart on conflict, famine, camps and executions](charts/political-systems-religions-all-deaths.png) was opened and compared with the figure used. This was done by Claude, which also made the chart, so it is not an independent review. Date is Pacific/Auckland.

**Result:** the averages and the order of the groups stay almost the same. Other authoritarian countries stay at 13.0 deaths per 100,000 people a year and Muslim-majority countries at 9.1. El Salvador moves from the high class to the moderate one. First place still rests on one weak figure, for the Central African Republic.

Every row and link is in the [source table](data/added-deaths-and-sources-2016-2025.csv). `more_links` holds further pages.

## Corrected

| Figure | Before | Now | Why |
|---|---|---|---|
| Syria, deaths under torture | 2,929 | 2,558 | The old figure could not be traced. This is the sum of ten yearly counts by the Syrian Network for Human Rights. The 2018 count (976) may include people who died earlier |
| Bangladesh, extrajudicial killings | 1,439 | 1,577 | The source has [counts for each year](https://www.bonikbarta.com/home/news_description/394793/2699-Extrajudicial-Killings-677-Enforced-Disappearances-in-15-Years). The old figure was an equal share of a 15-year total |
| El Salvador, prison deaths | 554 | 473 | 554 ran to August 2026, outside the period. [473](https://www.eldiariodehoy.com/noticias/nacionales/un-reo-del-regimen-murio-cada-tres-dias-durante-2025/54853/2025/) runs to 22 December 2025 |
| Myanmar, political prisoners | 223 | 214 | 223 ran to May 2026. The [January 2026 count](https://www.thejakartapost.com/world/2026/02/01/thousands-marched-for-democracy-in-myanmar-some-died-in-prison) is 273, minus 59 earthquake deaths |
| Philippines, drug war killings | 8,600 | 8,663 | 8,600 was the UN News rounding |
| Central African Republic, high estimate | 100,000 | 190,000 | See below. The best estimate is unchanged |
| Sudan famine, low estimate | 1,159 | 1,050 | The old figure probably counted 109 deaths twice |
| Georgia, type of democracy | Semi-presidential | Parliamentary republic | Wikipedia lists it as parliamentary. This changes two small rows, not the main groups |

## Weakest figures

- **Central African Republic, 100,000.** The [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11603759/) prints "100,000+", which it uses for mass deaths where the data are lacking. It is a floor, not a count. A [Columbia University survey](https://www.publichealth.columbia.edu/news/extreme-mortality-rate-found-central-african-republic) found 5.6% of people died in 2022, [about 190,000 more than the UN estimate](https://undark.org/2024/01/24/central-african-republic-mortality/). The government rejects the survey and a UN expert called its rate impossible. Violence was 6% of the deaths.
- **Syria famine, 67,000.** Also "100,000+" in the same study, shared equally over 12 years.
- **Sudan famine, 51,000.** One [UK statement](https://www.gov.uk/government/speeches/there-is-famine-in-sudan-and-that-famine-is-entirely-man-made-uk-statement-at-the-un-security-council) that 100 people would die that day, carried forward to the end of 2025.
- **North Korea camps, 35,000.** 80,000 to 120,000 prisoners times one former guard's report on one camp (1,500 to 2,000 deaths a year among 50,000 people).
- **China executions, 20,200.** [Dui Hua](https://duihua.org/?p=221) gives 2,000, 2,200 and 2,000 for 2016 to 2018. Later years are carried forward.
- **Gaza hunger and disease, 12,675.** A survey to January 2025, extended in proportion to August 2025 by the [World Peace Foundation](https://worldpeacefoundation.org/blog/how-many-people-have-died-of-famine-in-gaza-updated/).
- **North Korea executions, 197.** Includes death sentences, and some cases from 2015.
- **Saudi border killings, 655.** [Ten interviewees' estimates](https://www.hrw.org/report/2023/08/21/they-fired-us-rain/saudi-arabian-mass-killings-ethiopian-migrants-yemen-saudi), not a confirmed count.

## Matched

| Source | What was compared | Result |
|---|---|---|
| [UCDP 26.1](https://ucdp.uu.se/downloads/), [V-Dem v16](https://v-dem.net/data/the-v-dem-dataset/), [Political Terror Scale](https://www.politicalterrorscale.org/Data/Download.html), [UNHCR and IDMC](https://api.unhcr.org/population/v1/) | Downloaded again and the chart rerun | Identical data. Known gap: Palestine is 62,626 battle deaths in the chart and 62,630 when added up from the events |
| Pew Research Center, [religion by country, 2010 to 2020](https://www.pewresearch.org/religion/feature/religious-composition-by-country-2010-2020/), read through [Our World in Data](https://ourworldindata.org/grapher/most-common-religion) | Largest religion in 2020 | 199 of 200 match. Kosovo is not in that file |
| Pew, [Shia share by country, 2009](https://www.pewresearch.org/wp-content/uploads/sites/7/2009/10/Shiarange.pdf), and [Global Christianity, 2011](https://www.pewresearch.org/wp-content/uploads/sites/20/2011/12/Christianity-fullreport-web.pdf) | Used to split Muslims and Christians | Exact pages linked. The Shia table was opened, the shares were not compared one by one |
| Freedom House, [scores](https://freedomhouse.org/country/scores), read through [Our World in Data](https://ourworldindata.org/grapher/political-regime-dem-fh) | Nine small states V-Dem does not rate | All nine are electoral democracies in every year from 2016 to 2025 |
| Wikipedia, [countries by system of government](https://en.wikipedia.org/wiki/List_of_countries_by_system_of_government) | Types of democracy | Georgia corrected. Peru, Namibia and Austria are placed by hand: Wikipedia puts them under president-parliamentary systems. Barbados was a monarchy until 2021 |
| Amnesty International, yearly reports: [2016](https://www.amnesty.org.uk/files/2017-04/ACT5057402017%20EN%20webRS2.pdf), [2017](https://www.amnesty.se/documents/14/Dodsstraffsrapporten_2017.pdf), [2018](https://ecoi.net/en/file/local/2006174/ACT5098702019ENGLISH.PDF), [2019](https://www.amnesty.fi/uploads/2021/03/act5018472020english.pdf), [2020](https://www.ecoi.net/en/file/local/2049793/ACT5037602021ENGLISH.PDF), [2021](https://www.amnesty.org/en/wp-content/uploads/2023/03/ACT5054182022ENGLISH.pdf), [2022](https://www.amnesty.org/en/wp-content/uploads/2023/05/ACT5065482023ENGLISH.pdf), [2023](https://www.amnesty.org/en/wp-content/uploads/2024/05/ACT5079522024ENGLISH.pdf), [2024](https://www.amnesty.org.au/wp-content/uploads/2025/04/Amnesty-Death-Sentences-and-Executions-2024.pdf), [2025](https://www.amnestyusa.org/wp-content/uploads/2026/05/Amnesty-International-Global-Report-Death-Sentences-and-Executions-2025.pdf) | Every country and year | All match. Amnesty counts a bare "+" as 2, and so does the chart |
| Physicians for Human Rights Israel, [98 deaths](https://www.972mag.com/98-palestinian-deaths-israeli-custody-prison-torture/) | Oct 2023 to Nov 2025 | Matches |
| All other rows in the source table | Number and period | Match, apart from the corrections above |

## Not checked

The estimates of foreign air strikes, which only charts 8 and 9 use, were not opened again.
