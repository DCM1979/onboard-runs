# Dev run 2026-12-08 14:10 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 4 | 1.1 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 7 | 1.4 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 86.6 h |
| Tony | Troll Priest | 6 | 1.1 h |
| Pointibit | Tauren Warrior | 5 | 0.6 h |
| Obey | Orc Hunter | 13 | 7.5 h |
| Worldsworst | Scourge Rogue | 6 | 1.1 h |

## Guide steps

792 steps in the log, 91 new since the last dev run.
New steps: estimated 16782 s, took 28220 s (168% of estimate), 545975 XP. Levels 9 to 60.
By kind: turnin 41, pickup 24, objective 22, service 4

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-07 21:05 | Obey | pickup | 816 | 1411 | 35 s | 3621 s |
| 2026-12-08 03:38 | Zarzu | objective | 8277 | 1451 | 299 s | 2096 s |
| 2026-12-08 04:09 | Zarzu | objective | 8278 | 1451 | 315 s | 1703 s |
| 2026-12-07 20:34 | Obey | pickup | 835 | 1411 | 74 s | 1347 s |
| 2026-12-08 03:22 | Zarzu | objective | 8280 | 1451 | 278 s | 1384 s |
| 2026-12-08 04:21 | Zarzu | objective | 8321 | 1451 | 427 s | 1456 s |
| 2026-12-08 04:13 | Zarzu | turnin | 1124 | 1451 | 67 s | 963 s |
| 2026-12-07 19:57 | Obey | objective | 817 | 1411 | 527 s | 1290 s |
| 2026-12-07 20:52 | Obey | objective | 835 | 1411 | 327 s | 1079 s |
| 2026-12-08 04:29 | Zarzu | objective | 8279 | 1451 | 523 s | 1061 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 5 warnings, 395 info.

Top problems:

- 3x W perf: panel draw took 50+ ms in one frame
- 1x W panel: forbidden: UNKNOWN()
- 1x W perf: panel draw took 100+ ms in one frame

Files: `Dromos-Thunderstick-OnBoard.lua`, `Namtaru-Blooddrinker-OnBoard.lua`, `Obey-Thepet-OnBoard.lua`, `Scoutmaster-Khevin-OnBoard.lua`, `Tony-Thetouched-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
