"""GitHub Action step: checks the report in an issue body and saves it under reports/."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import report

def output(**values):
    with open(os.environ.get("GITHUB_OUTPUT", os.devnull), "a") as out:
        for key, value in values.items():
            out.write("%s=%s\n" % (key, str(value).replace("\n", " ")))

text = report.extract(os.environ.get("BODY", ""))
data, reason = report.parse(text)
if not data:
    output(ok="false", reason=reason)
    sys.exit(0)
run_id = re.sub(r"[^0-9a-f]", "", data["run_id"])[:16] or "unknown"
# One file per character run: a newer paste of the same run replaces the older one.
path = os.path.join("reports", "%s.txt" % run_id)
os.makedirs("reports", exist_ok=True)
with open(path, "w") as out:
    out.write(text + "\n")
output(ok="true", summary="%s %s level %d, %d levels, %d hubs, %d quests" % (
    data["race"], data["cls"], data["level"], len(data["levels"]), len(data["hubs"]), len(data["quests"])))
