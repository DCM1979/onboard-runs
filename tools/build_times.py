"""Rebuilds TIMES.md and times.json from every report in reports/."""
import glob, json, os, statistics, sys
sys.path.insert(0, os.path.dirname(__file__))
import report

def dur(seconds):
    seconds = int(round(seconds))
    h, m, s = seconds // 3600, seconds % 3600 // 60, seconds % 60
    return "%dh %02dm" % (h, m) if h else "%dm %02ds" % (m, s)

runs = []
for path in sorted(glob.glob("reports/*.txt")):
    data, _ = report.parse(open(path).read().strip())
    if data:
        runs.append(data)

levels, hubs, quests = {}, {}, {}
for run in runs:
    for level, seconds in run["levels"].items():
        levels.setdefault(level, []).append(seconds)
    for hub in run["hubs"]:
        if hub["seconds"] >= 60:
            hubs.setdefault((hub["label"], hub["map"]), []).append(hub)
    for quest in run["quests"]:
        if quest["actual"] > 0:
            quests.setdefault(quest["id"], []).append(quest)

summary = {
    "runs": len(runs),
    "levels": {lvl: {"median": statistics.median(v), "runs": len(v)} for lvl, v in sorted(levels.items())},
    "hubs": [{"label": k[0], "map": k[1], "median": statistics.median(h["seconds"] for h in v),
              "xpPerHour": sum(h["xp"] for h in v) * 3600 / max(1, sum(h["seconds"] for h in v)), "runs": len(v)}
             for k, v in hubs.items()],
    "quests": {qid: {"median": statistics.median(q["actual"] for q in v),
                     "estimate": statistics.median(q["estimate"] for q in v),
                     "xpPerHour": sum(q["xp"] for q in v) * 3600 / max(1, sum(q["actual"] for q in v)), "runs": len(v)}
               for qid, v in sorted(quests.items())},
}
with open("times.json", "w") as out:
    json.dump(summary, out, indent=1)

lines = ["# OnBoard leveling times", "",
         "Built automatically from %d run reports. Medians of active play time." % len(runs), ""]
lines += ["## Time per level", "", "| Level | Median | Runs |", "|---|---|---|"]
for lvl, row in summary["levels"].items():
    lines.append("| %d | %s | %d |" % (lvl, dur(row["median"]), row["runs"]))
lines += ["", "## Hubs (fastest XP/hr first)", "", "| Hub | Map | Median time | XP/hr | Runs |", "|---|---|---|---|---|"]
for hub in sorted(summary["hubs"], key=lambda h: -h["xpPerHour"]):
    lines.append("| %s | %d | %s | %d | %d |" % (hub["label"], hub["map"], dur(hub["median"]), hub["xpPerHour"], hub["runs"]))
lines += ["", "## Quests (slowest XP/hr first: pruning candidates)", "",
          "| Quest | Median time | Planned | XP/hr | Runs |", "|---|---|---|---|---|"]
for qid, row in sorted(summary["quests"].items(), key=lambda kv: kv[1]["xpPerHour"]):
    lines.append("| [%d](https://www.wowhead.com/classic/quest=%d) | %s | %s | %d | %d |" % (
        qid, qid, dur(row["median"]), dur(row["estimate"]), row["xpPerHour"], row["runs"]))
with open("TIMES.md", "w") as out:
    out.write("\n".join(lines) + "\n")
print("built from %d runs" % len(runs))
