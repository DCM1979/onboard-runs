# Dev run 2026-11-30 12:37 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 4 | 1.0 h |
| Burnt | Tauren Druid | 1 | 0.0 h |
| Zarzu | Orc Mage | 60 | 33.2 h |
| Obey | Orc Hunter | 9 | 4.9 h |
| Scoutmaster | Scourge Paladin | 5 | 0.9 h |

## Guide steps

311 steps in the log, 103 new since the last dev run.
New steps: estimated 6674 s, took 19693 s (295% of estimate), 1084995 XP. Levels 60 to 60.
By kind: turnin 58, objective 24, pickup 19, service 2

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-11-29 22:19 | Zarzu | objective | 93952 | 2482 | 198 s | 2314 s |
| 2026-11-30 04:45 | Zarzu | objective | 93827 | 2482 | 174 s | 1699 s |
| 2026-11-29 22:48 | Zarzu | objective | 93747 | 2482 | 150 s | 1617 s |
| 2026-11-30 04:05 | Zarzu | objective | 96616 | 2482 | 187 s | 1509 s |
| 2026-11-30 00:57 | Zarzu | turnin | 93680 | 1424 | 5 s | 1054 s |
| 2026-11-30 03:40 | Zarzu | objective | 93826 | 2482 | 114 s | 979 s |
| 2026-11-30 05:10 | Zarzu | turnin | 96998 | 2482 | 5 s | 604 s |
| 2026-11-30 04:01 | Zarzu | objective | 95026 | 2482 | 145 s | 685 s |
| 2026-11-30 04:31 | Zarzu | turnin | 93615 | 2482 | 5 s | 385 s |
| 2026-11-29 21:52 | Zarzu | objective | 95378 | 2482 | 189 s | 508 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 8 warnings, 392 info.

Top problems:

- 7x W perf: panel 1 s tick took 50+ ms in one frame
- 4x W perf: planner slice took 50+ ms in one frame

Files: `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
