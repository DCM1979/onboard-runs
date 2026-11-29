# Dev run 2026-11-29 14:11 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 4 | 1.0 h |
| Burnt | Tauren Druid | 1 | 0.0 h |
| Zarzu | Orc Mage | 60 | 24.4 h |
| Obey | Orc Hunter | 9 | 4.9 h |
| Scoutmaster | Scourge Paladin | 5 | 0.9 h |

## Guide steps

207 steps in the log, 111 new since the last dev run.
New steps: estimated 10512 s, took 9310 s (89% of estimate), 716878 XP. Levels 2 to 60.
By kind: turnin 60, pickup 21, service 16, objective 14

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-11-29 04:01 | Zarzu | turnin | 94296 | 1444 | 334 s | 731 s |
| 2026-11-28 14:47 | Zarzu | turnin | 95318 | 2482 | 46 s | 415 s |
| 2026-11-29 05:15 | Scoutmaster | objective | 3901 | 1420 | 297 s | 515 s |
| 2026-11-28 19:34 | Zarzu | service | -6621280 | 1424 | 25 s | 218 s |
| 2026-11-29 05:16 | Scoutmaster | turnin | 90902 | 1420 | 5 s | 184 s |
| 2026-11-29 04:53 | Zarzu | objective | 86746 | 1447 | 303 s | 481 s |
| 2026-11-29 05:16 | Scoutmaster | turnin | 376 | 1420 | 5 s | 171 s |
| 2026-11-28 18:32 | Zarzu | turnin | 4903 | 1418 | 54 s | 207 s |
| 2026-11-28 18:39 | Zarzu | turnin | 4724 | 1418 | 5 s | 128 s |
| 2026-11-29 05:24 | Scoutmaster | objective | 380 | 1420 | 310 s | 395 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 9 warnings, 391 info.

Top problems:

- 3x W perf: planner slice took 50+ ms in one frame
- 2x W perf: panel 1 s tick took 50+ ms in one frame
- 2x W marker: a raid marker asked 3 s ago is still not on nameplate1 (in group: false)
- 1x W marker: a raid marker asked 3 s ago is still not on nameplate1 (in group: true)
- 1x W marker: a raid marker asked 3 s ago is still not on nameplate3 (in group: false)
- 1x W perf: panel draw took 50+ ms in one frame

Files: `Obey-Thepet-OnBoard.lua`, `Scoutmaster-Khevin-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
