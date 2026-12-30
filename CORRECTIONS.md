# Corrections and replaced versions

## 24 December 2026 (Cecil GPT Dot)

Release date: **2026-12-24 (Pacific/Auckland)**. This dates the correction, not the observations in the CSVs. Also on this date, the original compilation credit was made explicit as **(Claude Opus 5.6)**; the credit-only change did not alter statistics.

[Targeted world-data corrections and primary sources](world-data/AUDIT-2026-12-24.md). Original values are attributed to (Claude Opus 5.6). The current age-by-orientation cross-tab is withheld for privacy; Git history was not rewritten. This update does not reissue the 14 charts.

## 24 December 2026 (Claude Opus 5.6)

Added [one list of everything left out](OMISSIONS.md), with reasons and original sources. No figures changed.

## 24 December 2026 — gap supplement (Cecil GPT Dot)

Added [independently sourced data and scope notes](world-data/GAP-SUPPLEMENT-2026-12-24.md), including published youth aggregates, homicide, police records, Somalia’s drought-related excess mortality, and reusable modern boundaries. Original privacy protections and blanks stay in place; no legacy charts were reissued.

## 30 December 2026 (Claude Opus 5.6)

Opened the sources behind chart 7 and corrected charts 7, 8 and 9. Changed figures: Syria torture deaths (2,929 to 2,558), Bangladesh killings (1,439 to 1,577), El Salvador prison deaths (554 to 473), Myanmar prisoners (223 to 214), Philippines (8,600 to 8,663), two low or high estimates, and Georgia's type of democracy. The El Salvador, Myanmar and Philippines figures were also corrected in the [ten-year tolls file](world-data/conflict/ten-year-tolls-spread-over-years.csv). The order of the groups did not change. [Full source check](conflict-and-religion/CHART-7-SOURCE-CHECK.md).

## Replaced charts

Only current charts are in this repository. Replaced versions were left out so that nobody quotes them by mistake.

| Chart | Replaced | What changed |
|---|---|---|
| 1 | v1 to v3 | v1 to v3 gave Israel and Palestine one joint rate, which wrongly put Israel in "high conflict" for battle deaths. v4 splits the deaths by location. v3 had already changed the colors so that red means high on both measures. |
| 2 | v1 | Same Israel and Palestine split. |
| 5 | v1 | v1 counted battle deaths only. v2 adds killings of civilians, which moved the Christian total above the Muslim one, mainly because of Rwanda. |
| 6 | v1 and v2 | v1 and v2 had a group for states run by Islamic religious authority. v3 puts all Muslim-majority countries in one group instead, which also changes the other groups. |
| 7 | Four earlier equal-weight charts | They left out famine, prisons and executions, and at first political systems and killings of civilians. Adding them moved "other authoritarian" above Muslim-majority. |
| 10 | 1900–2025 version, and v1 for 2016–2025 | The period was changed to match the other charts. v2 draws both sections on one scale and adds death counts. |
| 11 | 1900–2025 version | Figures from before 2016 were replaced or dropped. |

## 23 December 2026, after publication

- **Chart 6: Croatia was missing after 1991.** `calc.py` replaced Croatia's whole population record with its 1941–1945 one, so its people and government type from 1992 on were dropped. Deaths caused by its government were already counted. It now counts as "other military or authoritarian" for 1992–1999 and "liberal and electoral democracy" for 2000–2025, following V-Dem. This adds about 0.03 and 0.11 billion person-years to those groups, and 0.15 billion to the Christian group. No share on the chart moves by more than 0.03 percentage points, and no ranking changes.
- **Chart 13: one more winner counted as "asexual by action".** Rebuilding the list with a source for every name gave 14 men, not 13. The men's bar goes from 8.8% to 9.4% (science 12.3% to 13.4%), and unknown winners go from 125 to 124. Other bars shift by up to 0.9 points. The names of winners who have died are now published, with sources.
- **Chart 13: the trans and non-binary bar was misleading.** It covered Canada only without saying clearly that it was not a world figure. It also drew the rate within each group as one 100% bar, which looked like the make-up of the workforce. The section is now headed "Canada and New Zealand only". Canada's actual workforce has its own bar (99.7% men and women who are not trans, 0.3% trans or non-binary, about 3,600 of 1,210,000), and rates are separate bars. New Zealand degree subjects were added, and "non-binary" is defined on the chart. The Canadian rates themselves are unchanged.
- **Chart 13: printed labels could total 101%.** They were rounded to whole numbers. The data was right. Labels now have one decimal and total exactly 100.0% in every full bar.
- **Chart 13: actual and adjusted numbers are now side by side.** The first version showed mostly adjusted figures. The actual counts for Canadian workers and US survey respondents are our own calculations. The US rates are now separate bars too. The columns and measure names in the data file changed. No Nobel count changed, apart from the correction above.
- **Data added:** the [world-data](world-data/README.md) folder. It changes no chart.
- **Figures released:** see [SOURCES.md](SOURCES.md#withheld-on-purpose).

## Found while preparing this repository, and not yet fixed


- Chart 10's data file does not list the population sizes behind its percentages.
- Chart 11's data file has no link for each cell.
- Two hand-entered UCDP totals differ by 4 deaths from what the scripts add up: Palestine 62,626 against 62,630, and Israel 788 against 784. Four deaths fall on different sides of the border in the two counts. `who.py` prints this as a mismatch. It does not change any ranking.
- Charts 1 and 4 to 9 use UCDP's count for Gaza, while chart 10 uses a household survey, so their numbers differ.

Later corrections will be added here.
