# Dev run 2026-12-16 14:10 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 8 | 2.3 h |
| Dromos | Orc Shaman | 8 | 2.6 h |
| Scoutmaster | Scourge Paladin | 10 | 2.6 h |
| Burnt | Tauren Druid | 5 | 1.0 h |
| Zarzu | Orc Mage | 60 | 139.2 h |
| Tony | Troll Priest | 7 | 1.2 h |
| Pointibit | Tauren Warrior | 6 | 0.9 h |
| Obey | Orc Hunter | 13 | 8.2 h |
| Worldsworst | Scourge Rogue | 9 | 2.2 h |

## Guide steps

1000 steps in the log, 63 new since the last dev run.
New steps: estimated 4501 s, took 1114143 s (24753% of estimate), 25820 XP. Levels 6 to 60.
By kind: pickup 23, turnin 21, objective 12, service 7

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-15 18:06 | Worldsworst | objective | 404 | 1420 | 284 s | 909765 s |
| 2026-12-15 17:58 | Worldsworst | turnin | 367 | 1420 | 27 s | 193836 s |
| 2026-12-15 14:13 | Dromos | objective | 96825 | 1411 | 369 s | 3840 s |
| 2026-12-15 14:36 | Dromos | objective | 837 | 1411 | 344 s | 1369 s |
| 2026-12-15 18:11 | Worldsworst | pickup | 368 | 1420 | 5 s | 542 s |
| 2026-12-15 18:41 | Worldsworst | pickup | 99144 | 1420 | 76 s | 483 s |
| 2026-12-15 18:28 | Worldsworst | objective | 375 | 1420 | 231 s | 602 s |
| 2026-12-15 18:57 | Worldsworst | pickup | 97558 | 1420 | 5 s | 305 s |
| 2026-12-15 18:11 | Worldsworst | turnin | 404 | 1420 | 19 s | 309 s |
| 2026-12-15 18:56 | Worldsworst | turnin | 359 | 1420 | 87 s | 355 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 17 warnings, 383 info.

Top problems:

- 12x W perf: char: select took 50+ ms in one frame
- 5x W perf: planner slice took 50+ ms in one frame
- 5x W perf: panel draw took 50+ ms in one frame
- 1x W perf: panel draw took 100+ ms in one frame
- 1x W perf: observe: ZONE_CHANGED took 50+ ms in one frame
- 1x W perf: panel 1 s tick took 50+ ms in one frame
- 1x W panel: forbidden: UNKNOWN()

Files: `Burnt-Gatherer-OnBoard.lua`, `Dromos-Thunderstick-OnBoard.lua`, `Tony-Thetouched-OnBoard.lua`, `Worldsworst-Assassin-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
