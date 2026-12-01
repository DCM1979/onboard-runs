# Dev run 2026-12-01 11:46 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 4 | 1.1 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 7 | 1.4 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 38.3 h |
| Tony | Troll Priest | 1 | 0.0 h |
| Pointibit | Tauren Warrior | 1 | 0.0 h |
| Obey | Orc Hunter | 9 | 4.9 h |
| Worldsworst | Scourge Rogue | 1 | 0.0 h |

## Guide steps

407 steps in the log, 96 new since the last dev run.
New steps: estimated 10813 s, took 50707 s (469% of estimate), 9676646 XP. Levels 1 to 60.
By kind: turnin 29, pickup 25, service 23, objective 19

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-11-30 22:09 | Zarzu | service | -3 | 1454 | 25 s | 34338 s |
| 2026-12-01 04:59 | Dromos | pickup | 97279 | 1411 | 40 s | 2214 s |
| 2026-12-01 04:26 | Scoutmaster | objective | 91209 | 1420 | 352 s | 1606 s |
| 2026-12-01 03:10 | Zarzu | turnin | 6601 | 1443 | 244 s | 1302 s |
| 2026-12-01 00:53 | Zarzu | service | -6120763 | 1446 | 25 s | 653 s |
| 2026-12-01 01:09 | Zarzu | service | -6120843 | 1435 | 25 s | 536 s |
| 2026-11-30 22:12 | Zarzu | turnin | 6569 | 1422 | 5 s | 508 s |
| 2026-12-01 00:42 | Zarzu | service | -6120803 | 1452 | 25 s | 480 s |
| 2026-12-01 03:37 | Burnt | objective | 780 | 1412 | 235 s | 612 s |
| 2026-12-01 04:54 | Scoutmaster | objective | 367 | 1420 | 240 s | 519 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 1 warnings, 399 info.

Top problems:

- 1x W perf: planner slice took 50+ ms in one frame

Files: `Burnt-Gatherer-OnBoard.lua`, `Dromos-Thunderstick-OnBoard.lua`, `Namtaru-Blooddrinker-OnBoard.lua`, `Obey-Thepet-OnBoard.lua`, `Pointibit-Whacker-OnBoard.lua`, `Scoutmaster-Khevin-OnBoard.lua`, `Tony-Thetouched-OnBoard.lua`, `Worldsworst-Assassin-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
