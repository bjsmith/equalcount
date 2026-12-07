# 2023 general election: Electoral Commission data

Official count, from https://www.electionresults.govt.nz/electionresults_2023/statistics/

- `split-votes-electorate-1.csv` … `-72.csv`: split-vote statistics for each electorate
  (party vote × candidate vote, exact row totals, percentages to two decimals).
  Files 1–65 are general electorates, 66–72 Māori electorates. Fetched 5 December 2026.
  Port Waikato (39) has every percentage 0.00: its poll was cancelled.
- `split-votes-general.csv`, `split-votes-maori.csv`: the same, combined over general and Māori electorates.
- `votes-for-registered-parties-by-electorate.csv`: party votes by electorate (with a Combined Totals row).
- `overall-results-summary.csv`: the overall result.

Used by `vote_table_2023.py` (the 2023 vote table and the MMP-T-121 worked example).
