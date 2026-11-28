#!/usr/bin/env python3
"""Save the developer's OnBoard SavedVariables as a dev run under dev-runs/.

WoW writes the files on /reload or logout. Copy them off the PC first, then:

    python3 tools/dev_upload.py ACCOUNT_FILE [CHAR_FILE ...]

ACCOUNT_FILE is WTF/Account/<ACCOUNT>/SavedVariables/OnBoard.lua.
Each CHAR_FILE is WTF/Account/<ACCOUNT>/<realm id>/<Char-Realm>/SavedVariables/OnBoard.lua;
the character name is read from the path.

Nothing is written when no file changed since the last dev run (exit code 3).
Otherwise a folder dev-runs/<UTC date>_<time>/ gets the raw files plus SUMMARY.md,
and dev-runs/index.json and dev-runs/README.md are updated. Commit and push afterwards.
"""
import hashlib
import json
import os
import re
import shutil
import sys
from collections import Counter
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "dev-runs")
sys.path.insert(0, HERE)
import luasv  # noqa: E402


def md5(path):
    with open(path, "rb") as handle:
        return hashlib.md5(handle.read()).hexdigest()


def utc(epoch):
    try:
        return datetime.fromtimestamp(int(epoch), timezone.utc).strftime("%Y-%m-%d %H:%M")
    except (TypeError, ValueError, OverflowError, OSError):
        return "?"


def char_name(path):
    parts = os.path.normpath(path).split(os.sep)
    if len(parts) >= 3 and parts[-2] == "SavedVariables":
        return parts[-3]
    return os.path.basename(os.path.dirname(path)) or "character"


def load(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        return luasv.parse_saved_variables(handle.read())


def summary(account, since, saved_at):
    lines = ["# Dev run %s UTC" % saved_at, ""]
    acct = account.get("OnBoardAccount") or {}

    chars = acct.get("characters") or {}
    if chars:
        lines += ["## Characters", "", "| Character | Race / class | Level | Tracked time |", "|---|---|---|---|"]
        for info in chars.values():
            if not isinstance(info, dict):
                continue
            hours = (info.get("elapsed") or 0) / 3600.0
            lines.append("| %s | %s %s | %s | %.1f h |" % (
                (info.get("name") or "?").rstrip("-"), info.get("race", "?"),
                (info.get("class") or "?").title(), info.get("level", "?"), hours))
        lines.append("")

    steps = [s for s in luasv.as_list(acct.get("stepLog")) if isinstance(s, dict)]
    new = [s for s in steps if (s.get("at") or 0) > since]
    lines += ["## Guide steps", ""]
    lines.append("%d steps in the log, %d new since the last dev run." % (len(steps), len(new)))
    if new:
        est = sum(s.get("estimate") or 0 for s in new)
        act = sum(s.get("actual") or 0 for s in new)
        xp = sum(s.get("xp") or 0 for s in new)
        lines.append("New steps: estimated %d s, took %d s (%.0f%% of estimate), %d XP. Levels %s to %s." % (
            est, act, 100.0 * act / est if est else 0, xp,
            min(s.get("level") or 0 for s in new), max(s.get("level") or 0 for s in new)))
        kinds = Counter(s.get("kind") or "?" for s in new)
        lines.append("By kind: " + ", ".join("%s %d" % kv for kv in kinds.most_common()))
        slow = sorted(new, key=lambda s: (s.get("actual") or 0) - (s.get("estimate") or 0), reverse=True)[:10]
        lines += ["", "Slowest against estimate:", "", "| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |",
                  "|---|---|---|---|---|---|---|"]
        for s in slow:
            lines.append("| %s | %s | %s | %s | %s | %s s | %s s |" % (
                utc(s.get("at")), s.get("who", ""), s.get("kind", ""), s.get("quest", ""), s.get("map", ""),
                s.get("estimate", ""), s.get("actual", "")))
    lines.append("")

    log = [e for e in luasv.as_list((acct.get("log") or {}).get("entries")) if isinstance(e, dict)]
    fresh = [e for e in log if (e.get("t") or 0) > since]
    counts = Counter(e.get("lv") for e in fresh)
    lines += ["## Diagnostic log", "",
              "%d entries kept, %d new: %d errors, %d warnings, %d info." % (
                  len(log), len(fresh), counts.get("E", 0), counts.get("W", 0), counts.get("I", 0))]
    problems = Counter()
    for e in fresh:
        if e.get("lv") in ("E", "W"):
            problems[(e.get("lv"), e.get("src"), e.get("msg"))] += e.get("n") or 1
    if problems:
        lines += ["", "Top problems:", ""]
        for (lv, src, msg), n in problems.most_common(15):
            lines.append("- %dx %s %s: %s" % (n, lv, src, (msg or "").replace("|", "/")[:200]))
    lines.append("")
    return "\n".join(lines), len(new)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    account_path, char_paths = argv[0], argv[1:]
    os.makedirs(OUT, exist_ok=True)
    index_path = os.path.join(OUT, "index.json")
    index = json.load(open(index_path)) if os.path.exists(index_path) else {"runs": [], "hashes": {}}

    files = {"account-OnBoard.lua": account_path}
    for path in char_paths:
        files["%s-OnBoard.lua" % char_name(path)] = path
    hashes = {name: md5(path) for name, path in files.items()}
    changed = {name for name, h in hashes.items() if index["hashes"].get(name) != h}
    if not changed:
        print("No change since the last dev run.")
        return 3

    saved_epoch = max(os.path.getmtime(p) for p in files.values())
    saved_at = datetime.fromtimestamp(saved_epoch, timezone.utc).strftime("%Y-%m-%d %H:%M")
    folder = datetime.fromtimestamp(saved_epoch, timezone.utc).strftime("%Y-%m-%d_%H%M")
    target = os.path.join(OUT, folder)
    os.makedirs(target, exist_ok=True)
    for name in sorted(changed | {"account-OnBoard.lua"}):
        shutil.copyfile(files[name], os.path.join(target, name))

    since = index["runs"][-1]["epoch"] if index["runs"] else 0
    text, new_steps = summary(load(account_path), since, saved_at)
    text += "\nFiles: " + ", ".join("`%s`" % n for n in sorted(changed | {"account-OnBoard.lua"})) + "\n"
    with open(os.path.join(target, "SUMMARY.md"), "w") as out:
        out.write(text)

    index["hashes"].update(hashes)
    index["runs"].append({"folder": folder, "epoch": int(saved_epoch), "saved": saved_at,
                          "files": sorted(changed | {"account-OnBoard.lua"}), "newSteps": new_steps})
    with open(index_path, "w") as out:
        json.dump(index, out, indent=1, sort_keys=True)
    with open(os.path.join(OUT, "README.md"), "w") as out:
        out.write("# Dev runs\n\nThe developer's own OnBoard SavedVariables, uploaded after play sessions "
                  "by `tools/dev_upload.py`. Each folder holds the raw files and a SUMMARY.md.\n\n"
                  "| Saved (UTC) | New guide steps | Folder |\n|---|---|---|\n")
        for run in reversed(index["runs"]):
            out.write("| %s | %d | [%s](%s/SUMMARY.md) |\n" % (run["saved"], run["newSteps"], run["folder"], run["folder"]))
    print(target)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
