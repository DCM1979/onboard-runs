# Dev run 2026-12-09 14:10 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 4 | 1.1 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 7 | 1.4 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 91.6 h |
| Tony | Troll Priest | 6 | 1.1 h |
| Pointibit | Tauren Warrior | 5 | 0.6 h |
| Obey | Orc Hunter | 13 | 7.5 h |
| Worldsworst | Scourge Rogue | 6 | 1.1 h |

## Guide steps

807 steps in the log, 15 new since the last dev run.
New steps: estimated 5611 s, took 5334 s (95% of estimate), 159930 XP. Levels 60 to 60.
By kind: turnin 7, objective 4, pickup 3, service 1

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-09 02:31 | Zarzu | service | -759181 | 1427 | 2225 s | 2769 s |
| 2026-12-09 03:59 | Zarzu | objective | 8317 | 1451 | 524 s | 712 s |
| 2026-12-09 03:47 | Zarzu | objective | 8323 | 1451 | 524 s | 675 s |
| 2026-12-09 04:38 | Zarzu | pickup | 1185 | 1450 | 29 s | 42 s |
| 2026-12-09 04:47 | Zarzu | turnin | 8331 | 1451 | 5 s | 16 s |
| 2026-12-09 04:37 | Zarzu | pickup | 6845 | 1450 | 5 s | 1 s |
| 2026-12-09 04:27 | Zarzu | pickup | 6844 | 1451 | 5 s | 0 s |
| 2026-12-09 04:37 | Zarzu | turnin | 6845 | 1450 | 35 s | 19 s |
| 2026-12-09 04:37 | Zarzu | turnin | 6844 | 1450 | 81 s | 54 s |
| 2026-12-09 04:18 | Zarzu | turnin | 8323 | 1451 | 94 s | 39 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 5 warnings, 395 info.

Top problems:

- 7x W perf: panel draw took 50+ ms in one frame

Files: `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
