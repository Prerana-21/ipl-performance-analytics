# IPL Performance & Fan-Engagement Analytics (2008–2022)

**Goal:** Turn ball-by-ball cricket data into clear insights a sports-marketing team can use: team benchmarking,
fan-excitement trends, and athlete "star power".

**Data:** Public IPL dataset (Cricsheet-derived): 950 matches, ~226,000 deliveries, 2008–2022.
**Tools:** Python (Pandas), Chart.js dashboard, clean CSVs ready for Power BI / Tableau.

## Pipeline
1. **Collect** – download matches + ball-by-ball files
2. **Clean** – merge renamed franchises (Delhi Daredevils → Delhi Capitals, Kings XI → Punjab Kings), fix season labels
   ('2007/08', '2020/21'), drop super-over innings, define overs into Powerplay/Middle/Death phases
3. **Analyse** – team win %, titles, scoring & six trends, toss impact, phase run-rates, top players, venues
4. **Visualise** – `output/dashboard.html` + CSVs in `output/` for Power BI/Tableau

## Run it
```
pip install pandas
python analysis.py        # creates output/ (CSV tables + dashboard.html)
```

## Findings (computed in the script)
- Avg first-innings score rose from 161 (2008) to 171 (2022); sixes per match from 10.7 to 14.4
- Toss winners won only 51.7% of matches: the toss is not decisive
- 80% of captains chose to field first in 2022 (vs 55% in 2008)
- Death overs score 9.82 runs/over vs 7.66 in the powerplay
- Mumbai Indians lead with 5 titles; CSK have the best win rate among established teams

## Next steps (do these yourself to make it yours)
- Rebuild the dashboard in **Power BI** using the CSVs in `output/` (this is the strongest résumé signal for the PUMA role)
- Add a 1-page "marketing insights" report and a short slide deck
- Extend: player-level brand shortlist, season filter, sponsor-visibility analysis
