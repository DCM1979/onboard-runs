# Dev run 2026-12-12 14:11 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 8 | 2.3 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 10 | 2.5 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 109.9 h |
| Tony | Troll Priest | 6 | 1.1 h |
| Pointibit | Tauren Warrior | 5 | 0.6 h |
| Obey | Orc Hunter | 13 | 8.1 h |
| Worldsworst | Scourge Rogue | 6 | 1.1 h |

## Guide steps

929 steps in the log, 33 new since the last dev run.
New steps: estimated 10084 s, took 31705 s (314% of estimate), 310759 XP. Levels 60 to 60.
By kind: service 13, turnin 11, objective 7, pickup 2

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-11 23:34 | Zarzu | turnin | 5862 | 1422 | 341 s | 13573 s |
| 2026-12-12 01:27 | Zarzu | objective | 100361 | 1413 | 752 s | 8451 s |
| 2026-12-11 17:46 | Zarzu | service | -5184402 | 1422 | 15 s | 3798 s |
| 2026-12-12 02:36 | Zarzu | service | -4289470 | 1456 | 82 s | 1105 s |
| 2026-12-11 20:07 | Zarzu | objective | 5862 | 1422 | 565 s | 1106 s |
| 2026-12-12 02:56 | Zarzu | service | -4289470 | 1456 | 81 s | 563 s |
| 2026-12-12 02:36 | Zarzu | service | -4289471 | 1429 | 962 s | 1122 s |
| 2026-12-12 02:34 | Zarzu | turnin | 100363 | 1413 | 5 s | 79 s |
| 2026-12-11 15:47 | Zarzu | service | -5184399 | 1452 | 15 s | 70 s |
| 2026-12-11 19:07 | Zarzu | service | -5290060 | 1458 | 15 s | 45 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 27 warnings, 373 info.

Top problems:

- 10x W perf: panel draw took 50+ ms in one frame
- 9x W perf: char: select took 50+ ms in one frame
- 4x W perf: planner slice took 50+ ms in one frame
- 2x W perf: char: select took 100+ ms in one frame
- 1x W perf: observe: BAG_UPDATE_DELAYED took 50+ ms in one frame
- 1x W perf: observe: ZONE_CHANGED took 50+ ms in one frame
- 1x W perf: observe: QUEST_TURNED_IN took 50+ ms in one frame

Files: `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
