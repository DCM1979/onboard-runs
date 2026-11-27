"""Builds the leaderboards from reports/: fastest /played time to each milestone level, overall
and per class, plus fastest single levels. Writes LEADERBOARDS.md and the website page
docs/index.html (GitHub Pages, served from the docs folder). Names show only for runs exported
with /onboard export named; the rest show as "Anonymous" plus the start of their run id."""
import glob, html, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import report

MILESTONES = [10, 20, 30, 40, 50, 60]
TOP = 10
# A level faster than this is not a real leveling time (boosts, broken clocks): the run is left off.
MIN_LEVEL_SECONDS = 20
INTRO = ("Fastest /played time from level 1. Only runs that recorded every level on the way count. "
         "Want your name here? Export with /onboard export named.")

def dur(seconds):
    seconds = int(round(seconds))
    h, m, s = seconds // 3600, seconds % 3600 // 60, seconds % 60
    return "%dh %02dm" % (h, m) if h else "%dm %02ds" % (m, s)

def who(run):
    return run["name"] or "Anonymous %s" % run["run_id"][:4]

def character(run):
    return "%s %s" % (run["race"], run["cls"].title())

def to_level(run, target):
    """Played seconds from level 1 to target, only when every level on the way was recorded."""
    times = run["levels"]
    if any(times.get(level, 0) < MIN_LEVEL_SECONDS for level in range(1, target)):
        return None
    return sum(times[level] for level in range(1, target))

def sections(runs):
    """[(title, header, rows)] shared by the Markdown page and the website."""
    out = []
    for target in MILESTONES:
        ranked = sorted(((to_level(run, target), run) for run in runs if to_level(run, target) is not None),
                        key=lambda x: x[0])
        if not ranked:
            continue
        out.append(("Fastest to %d" % target, ["Player", "Character", "Time", "OnBoard"],
                    [[who(run), character(run), dur(t), run["version"]] for t, run in ranked[:TOP]]))
        best = {}
        for t, run in ranked:
            best.setdefault(run["cls"], (t, run))
        if len(best) > 1:
            out.append(("Fastest to %d by class" % target, ["Class", "Player", "Time"],
                        [[cls.title(), who(run), dur(t)] for cls, (t, run) in sorted(best.items(), key=lambda kv: kv[1][0])]))
    best_level = {}
    for run in runs:
        for level, s in run["levels"].items():
            if s >= MIN_LEVEL_SECONDS and (level not in best_level or s < best_level[level][0]):
                best_level[level] = (s, run)
    if best_level:
        out.append(("Fastest single level", ["Level", "Player", "Character", "Time"],
                    [[str(level), who(run), character(run), dur(s)] for level, (s, run) in sorted(best_level.items())]))
    return out

def markdown(runs, parts):
    lines = ["# OnBoard leaderboards", "", "%s From %d run reports." % (INTRO, len(runs)), ""]
    for title, header, rows in parts:
        lines += ["## " + title, "", "| # | " + " | ".join(header) + " |", "|---" * (len(header) + 1) + "|"]
        lines += ["| %d | %s |" % (rank, " | ".join(row)) for rank, row in enumerate(rows, 1)]
        lines.append("")
    return "\n".join(lines) + "\n"

def page(runs, parts, repo=None):
    esc = html.escape
    share = ('<a href="https://github.com/%s/issues/new?template=run-report.yml">Share your run</a>' % esc(repo)
             if repo else "Share your run from the repository's Issues tab")
    body = []
    for title, header, rows in parts:
        body.append("<section><h2>%s</h2><table><thead><tr><th>#</th>%s</tr></thead><tbody>%s</tbody></table></section>" % (
            esc(title), "".join("<th>%s</th>" % esc(h) for h in header),
            "".join("<tr><td>%d</td>%s</tr>" % (rank, "".join("<td>%s</td>" % esc(c) for c in row))
                    for rank, row in enumerate(rows, 1))))
    if not body:
        body.append("<p>No runs yet. Be the first!</p>")
    return """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>OnBoard leaderboards</title>
<style>
body{margin:0;font:15px/1.5 system-ui,sans-serif;background:#1b1512;color:#eadbc0}
main{max-width:860px;margin:0 auto;padding:24px 16px}
h1{color:#f4c542;margin:0 0 4px}h2{color:#f4c542;font-size:18px;margin:28px 0 8px}
p{color:#c9b89a}a{color:#7fc4ff}
table{width:100%%;border-collapse:collapse;background:#261e19;border:1px solid #4a3a2c}
th,td{padding:6px 10px;text-align:left;border-bottom:1px solid #3a2e24}
th{color:#f4c542;font-weight:600;background:#2f241d}
td:first-child,th:first-child{width:2.5em;color:#a08c6c}
tbody tr:first-child td{color:#ffd76a;font-weight:600}
footer{margin-top:32px;font-size:13px;color:#8a7a62}
</style></head><body><main>
<h1>OnBoard leaderboards</h1>
<p>%s From %d run reports. %s.</p>
%s
<footer>Updated %s UTC. Times are active /played time recorded by the OnBoard addon.</footer>
</main></body></html>
""" % (esc(INTRO), len(runs), share, "\n".join(body), time.strftime("%Y-%m-%d %H:%M", time.gmtime()))

if __name__ == "__main__":
    runs = []
    for path in sorted(glob.glob("reports/*.txt")):
        data, _ = report.parse(open(path).read().strip())
        if data:
            runs.append(data)
    parts = sections(runs)
    with open("LEADERBOARDS.md", "w") as out:
        out.write(markdown(runs, parts))
    os.makedirs("docs", exist_ok=True)
    with open("docs/index.html", "w") as out:
        out.write(page(runs, parts, os.environ.get("GITHUB_REPOSITORY")))
    print("leaderboards from %d runs" % len(runs))
