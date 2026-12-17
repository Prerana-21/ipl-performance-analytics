"""
IPL Performance & Fan-Engagement Analytics (2008-2022)
Pipeline: collect -> clean -> analyse -> export (CSV for Power BI/Tableau) -> dashboard (HTML)
Run:  python analysis.py
"""
import json, os, urllib.request
import pandas as pd

BASE = "https://raw.githubusercontent.com/atwyburde/IPL-Data-Analysis/main/Data/"
FILES = ["IPL_Matches_2008_2022.csv", "IPL_Ball_by_Ball_2008_2022.csv"]
os.makedirs("data", exist_ok=True); os.makedirs("output", exist_ok=True)

# ---------- 1. COLLECT ----------
for f in FILES:
    if not os.path.exists(f"data/{f}"):
        urllib.request.urlretrieve(BASE + f, f"data/{f}")
m = pd.read_csv("data/" + FILES[0])
d = pd.read_csv("data/" + FILES[1])

# ---------- 2. CLEAN ----------
RENAME = {"Delhi Daredevils": "Delhi Capitals", "Kings XI Punjab": "Punjab Kings",
          "Rising Pune Supergiants": "Rising Pune Supergiant"}
for c in ["Team1", "Team2", "TossWinner", "WinningTeam"]:
    m[c] = m[c].replace(RENAME)
d["BattingTeam"] = d["BattingTeam"].replace(RENAME)
m["Date"] = pd.to_datetime(m["Date"])
m["Year"] = m["Date"].dt.year                      # clean season key (raw has '2007/08', '2020/21')
m = m.drop_duplicates("ID")
m["has_result"] = m["WinningTeam"].notna()
d = d.merge(m[["ID", "Year", "Venue"]], on="ID", how="left")
d["phase"] = pd.cut(d["overs"], [-1, 5, 14, 19], labels=["Powerplay (1-6)", "Middle (7-15)", "Death (16-20)"])
d = d[d["innings"].isin([1, 2])]                   # drop super-over innings
CURRENT = ["Chennai Super Kings", "Mumbai Indians", "Kolkata Knight Riders", "Royal Challengers Bangalore",
           "Delhi Capitals", "Punjab Kings", "Rajasthan Royals", "Sunrisers Hyderabad",
           "Gujarat Titans", "Lucknow Super Giants"]

# ---------- 3. ANALYSE ----------
res = m[m.has_result]
# 3a Team performance
tm = pd.concat([m[["ID", "Team1"]].rename(columns={"Team1": "Team"}), m[["ID", "Team2"]].rename(columns={"Team2": "Team"})])
tm = tm.merge(m[["ID", "WinningTeam"]], on="ID")
tm = tm[tm.WinningTeam.notna()]
team = tm.groupby("Team").agg(Matches=("ID", "count"), Wins=("WinningTeam", lambda s: 0)).reset_index()
team["Wins"] = team["Team"].map(res.WinningTeam.value_counts()).fillna(0).astype(int)
team["WinPct"] = (team.Wins / team.Matches * 100).round(1)
finals = m[m.MatchNumber == "Final"]
team["Titles"] = team["Team"].map(finals.WinningTeam.value_counts()).fillna(0).astype(int)
team = team[team.Team.isin(CURRENT)].sort_values("WinPct", ascending=False)

# 3b Season trends
inn1 = d[d.innings == 1].groupby(["ID", "Year"]).total_run.sum().reset_index()
season = inn1.groupby("Year").total_run.mean().round(1).rename("AvgFirstInnings").to_frame()
season["Matches"] = m.groupby("Year").ID.count()
season["SixesPerMatch"] = (d[d.batsman_run == 6].groupby("Year").size() / season.Matches).round(1)
season["FoursPerMatch"] = (d[d.batsman_run == 4].groupby("Year").size() / season.Matches).round(1)
season["RunRate"] = (d.groupby("Year").total_run.sum() * 6 /
                     d[~d.extra_type.isin(["wides", "noballs"])].groupby("Year").size()).round(2)
season["FieldFirstPct"] = (res.groupby("Year").TossDecision.apply(lambda s: (s == "field").mean() * 100)).round(1)
season = season.reset_index()

# 3c Toss impact
toss_win_match = (res.TossWinner == res.WinningTeam).mean() * 100
chase_win = (res.WonBy == "Wickets").mean() * 100

# 3d Phase analysis
legal = d[~d.extra_type.isin(["wides", "noballs"])]
ph = d.groupby("phase", observed=True).agg(Runs=("total_run", "sum"), Wkts=("isWicketDelivery", "sum"))
ph["Balls"] = legal.groupby("phase", observed=True).size()
ph["RunRate"] = (ph.Runs * 6 / ph.Balls).round(2)
ph["WicketsPerMatch"] = (ph.Wkts / m.ID.nunique()).round(2)
ph = ph.reset_index()
ph["phase"] = ph["phase"].astype(str)

# 3e Players (star power for athlete marketing)
faced = d[d.extra_type != "wides"]
bat = d.groupby("batter").agg(Runs=("batsman_run", "sum"), Sixes=("batsman_run", lambda s: (s == 6).sum()))
bat["Balls"] = faced.groupby("batter").size()
bat["StrikeRate"] = (bat.Runs / bat.Balls * 100).round(1)
bat = bat[bat.Balls >= 1000].sort_values("Runs", ascending=False).reset_index()
NOT_BOWLER = ["run out", "retired hurt", "retired out", "obstructing the field"]
bowl = d[d.isWicketDelivery.eq(1) & ~d.kind.isin(NOT_BOWLER)].groupby("bowler").size().rename("Wickets")
bowl = bowl.sort_values(ascending=False).reset_index()
potm = res.Player_of_Match.value_counts().rename_axis("Player").reset_index(name="Awards")

# 3f Venues
v = inn1.merge(m[["ID", "Venue"]], on="ID").groupby("Venue").agg(Matches=("ID", "count"), AvgScore=("total_run", "mean"))
v = v[v.Matches >= 20].round(1).sort_values("AvgScore", ascending=False).reset_index()

# ---------- 4. EXPORT (clean tables for Power BI / Tableau) ----------
for name, df in {"team_performance": team, "season_trends": season, "phase_analysis": ph,
                 "top_batters": bat.head(25), "top_bowlers": bowl.head(25),
                 "player_of_match": potm.head(25), "venue_scoring": v}.items():
    df.to_csv(f"output/{name}.csv", index=False)
m.drop(columns=["Team1Players", "Team2Players"]).to_csv("output/matches_clean.csv", index=False)

# ---------- 5. INSIGHTS (numbers computed, not typed) ----------
s0, s1 = season.iloc[0], season.iloc[-1]
top_team = team.iloc[0]; most_titles = team.sort_values("Titles", ascending=False).iloc[0]
estab = team[team.Matches >= 100]; top_team = estab.iloc[0]  # min sample size
insights = [
    f"Scoring is rising: average first-innings score went from {s0.AvgFirstInnings:.0f} ({int(s0.Year)}) to {s1.AvgFirstInnings:.0f} ({int(s1.Year)}).",
    f"Fan-friendly big hitting: sixes per match grew from {s0.SixesPerMatch} to {s1.SixesPerMatch}.",
    f"Toss is not decisive: toss winners won only {toss_win_match:.1f}% of matches.",
    f"Captains prefer chasing: {s1.FieldFirstPct:.0f}% chose to field in {int(s1.Year)}, vs {s0.FieldFirstPct:.0f}% in {int(s0.Year)}.",
    f"{most_titles.Team} lead with {most_titles.Titles} titles; {top_team.Team} have the best win rate among established teams ({top_team.WinPct}%, 100+ matches).",
    f"The death overs (16-20) score at {ph.RunRate.iloc[2]} runs/over vs {ph.RunRate.iloc[0]} in the powerplay: peak excitement for audiences.",
]
data = {
    "kpi": {"matches": int(m.ID.nunique()), "seasons": int(m.Year.nunique()), "balls": int(len(d)),
            "sixes": int((d.batsman_run == 6).sum()), "toss": round(toss_win_match, 1), "chase": round(chase_win, 1)},
    "insights": insights,
    "season": season.to_dict("list"), "team": team.to_dict("list"), "phase": ph.to_dict("list"),
    "bat": bat.head(10)[["batter", "Runs", "StrikeRate"]].to_dict("list"),
    "bowl": bowl.head(10).to_dict("list"), "potm": potm.head(10).to_dict("list"),
    "venue": v.head(8)[["Venue", "AvgScore"]].to_dict("list"),
}
json.dump(data, open("output/dashboard_data.json", "w"))
html = open("dashboard_template.html", encoding="utf-8").read().replace("__DATA__", json.dumps(data))
open("output/dashboard.html", "w", encoding="utf-8").write(html)
print("\n".join(insights))
