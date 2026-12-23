# Corrections and replaced versions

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
- **Figures released:** see [SOURCES.md](SOURCES.md#withheld-on-purpose).

## Found while preparing this repository, and not yet fixed


- Chart 10's data file does not list the population sizes behind its percentages.
- Chart 11's data file has no link for each cell.
- Two hand-entered UCDP totals differ by 4 deaths from what the scripts add up: Palestine 62,626 against 62,630, and Israel 788 against 784. Four deaths fall on different sides of the border in the two counts. `who.py` prints this as a mismatch. It does not change any ranking.
- Charts 1 and 4 to 9 use UCDP's count for Gaza, while chart 10 uses a household survey, so their numbers differ.

Later corrections will be added here.
