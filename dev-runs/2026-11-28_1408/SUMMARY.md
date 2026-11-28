# Dev run 2026-11-28 14:08 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 4 | 1.0 h |
| Burnt | Tauren Druid | 1 | 0.0 h |
| Zarzu | Orc Mage | 58 | 11.7 h |
| Obey | Orc Hunter | 9 | 4.9 h |
| Scoutmaster | Scourge Paladin | 1 | 0.1 h |

## Guide steps

96 steps in the log, 96 new since the last dev run.
New steps: estimated 9357 s, took 22564 s (241% of estimate), 523254 XP. Levels 1 to 58.
By kind: turnin 34, pickup 32, service 18, objective 12

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-11-25 21:20 |  | objective | 784 | 1411 | 210 s | 4132 s |
| 2026-11-27 19:35 | Zarzu | service | -4011868 | 1454 | 68 s | 2739 s |
| 2026-11-27 21:24 | Zarzu | service | -6560083 | 1420 | 168 s | 2057 s |
| 2026-11-27 21:51 | Zarzu | service | -6560200 | 1420 | 25 s | 1630 s |
| 2026-11-27 21:22 | Zarzu | objective | 5098 | 1422 | 300 s | 1616 s |
| 2026-11-26 04:25 | Obey | objective | 96821 | 1411 | 362 s | 1332 s |
| 2026-11-28 13:57 | Zarzu | objective | 92609 | 2482 | 439 s | 1395 s |
| 2026-11-27 21:49 | Zarzu | objective | 964 | 1422 | 300 s | 1239 s |
| 2026-11-26 03:43 | Obey | turnin | 99048 | 1411 | 5 s | 661 s |
| 2026-11-25 21:52 |  | pickup | 96876 | 1411 | 151 s | 550 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 4 warnings, 396 info.

Top problems:

- 3x W route: WoW gave no zone map here
- 1x W perf: panel 1 s tick took 50+ ms in one frame

Files: `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
