# IPL Performance & Fan-Engagement Analytics (2008–2022)

A Python data analytics project that turns 950 IPL matches and 225,000+ ball-by-ball records into clear, marketing-ready insights: team benchmarking, fan-excitement trends and star-player performance, presented in an interactive dashboard.

## Why this project?
Sports brands and marketing teams need to know which teams are winning, what excites fans, and which athletes stand out. This project answers those questions with data: from raw match files to clean tables and a dashboard that anyone can read.

## Features
Data cleaning: merged renamed franchises (e.g. Delhi Daredevils → Delhi Capitals, Kings XI Punjab → Punjab Kings), standardised season labels, removed super-over innings

Team benchmarking: win % and titles for the current 10 franchises (with a minimum-matches filter so small samples don't mislead)

Fan-excitement trends: average first-innings score and sixes per match, season by season

Toss impact: does winning the toss really decide the match?

Match phases: runs per over in Powerplay, Middle and Death overs

Star power: top run scorers (strike rate included) and Player-of-the-Match leaders, useful for athlete-marketing shortlists

Venue analysis: highest-scoring grounds

Power BI / Tableau ready: every table is exported as a clean CSV

Interactive dashboard: 8 charts with KPI tiles and auto-generated key insights

## Key Findings
Average first-innings score rose from 161 (2008) to 171 (2022).

Sixes per match grew from 10.7 to 14.4.

Toss winners won only 51.7% of matches, so the toss is not decisive.

80% of toss winners chose to field first in 2022 (vs 55% in 2008).

Death overs (16–20) score 9.82 runs/over vs 7.66 in the Powerplay.

Mumbai Indians lead with 5 titles; Chennai Super Kings have the best win rate among established teams (58.2%, 100+ matches).

## Live Dashboard Link
https://prerana-21.github.io/ipl-performance-analytics/

## Prerequisites
Python 3.9 or higher (download). 
On Windows, tick "Add Python to PATH" during installation
pandas library (installed in the steps below)
An internet connection (the script downloads the dataset the first time, and the dashboard loads Chart.js online)
Any modern web browser (Chrome, Edge, Firefox)

## Example output
Scoring is rising: average first-innings score went from 161 (2008) to 171 (2022).
Fan-friendly big hitting: sixes per match grew from 10.7 to 14.4.
Toss is not decisive: toss winners won only 51.7% of matches.
Captains prefer chasing: 80% chose to field in 2022, vs 55% in 2008.
Mumbai Indians lead with 5 titles; Chennai Super Kings have the best win rate among established teams (58.2%, 100+ matches).
The death overs (16-20) score at 9.82 runs/over vs 7.66 in the powerplay: peak excitement for audiences.

## Project Structure
ipl-performance-analytics/

├── analysis.py                # Full pipeline: collect → clean → analyse → export

├── dashboard_template.html    # Dashboard design (Chart.js)

├── index.html                 # Published dashboard (GitHub Pages)

├── README.md
├── data/                      # Created on first run (raw IPL files)

└── output/                    # Created on run: CSV tables + dashboard.html

## Tech Stack
1.Language-	Python

2.Data analysis-	Pandas

3.Visualisation-	Chart.js, HTML, CSS, JavaScript

4.BI-ready exports-	CSV (for Power BI / Tableau)

5.Hosting-	GitHub Pages

6.Version control-	Git, GitHub




