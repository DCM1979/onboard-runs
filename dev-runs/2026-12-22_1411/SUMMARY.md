# Dev run 2026-12-22 14:11 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 10 | 3.6 h |
| Dromos | Orc Shaman | 8 | 2.6 h |
| Scoutmaster | Scourge Paladin | 25 | 18.5 h |
| Burnt | Tauren Druid | 10 | 3.1 h |
| Zarzu | Orc Mage | 60 | 164.3 h |
| Tony | Troll Priest | 9 | 2.1 h |
| Pointibit | Tauren Warrior | 9 | 1.8 h |
| Obey | Orc Hunter | 15 | 9.3 h |
| Worldsworst | Scourge Rogue | 9 | 2.2 h |

## Guide steps

1000 steps in the log, 93 new since the last dev run.
New steps: estimated 13318 s, took 213331 s (1602% of estimate), 155962 XP. Levels 21 to 25.
By kind: turnin 49, objective 22, pickup 13, service 9

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-22 12:33 | Scoutmaster | service | -6621280 | 1424 | 25 s | 41802 s |
| 2026-12-22 12:22 | Scoutmaster | objective | 528 | 1424 | 788 s | 33881 s |
| 2026-12-21 16:44 | Scoutmaster | pickup | 819 | 1413 | 444 s | 23974 s |
| 2026-12-21 16:44 | Scoutmaster | objective | 869 | 1413 | 297 s | 23538 s |
| 2026-12-21 16:44 | Scoutmaster | objective | 848 | 1413 | 297 s | 23322 s |
| 2026-12-22 00:05 | Scoutmaster | objective | 6543 | 1440 | 375 s | 11776 s |
| 2026-12-21 19:42 | Scoutmaster | turnin | 1060 | 1442 | 5 s | 7349 s |
| 2026-12-21 18:10 | Scoutmaster | turnin | 868 | 1413 | 5 s | 5164 s |
| 2026-12-21 18:17 | Scoutmaster | objective | 880 | 1413 | 283 s | 4224 s |
| 2026-12-22 02:27 | Scoutmaster | objective | 501 | 1424 | 508 s | 4447 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 8 warnings, 392 info.

Top problems:

- 5x W perf: planner slice took 50+ ms in one frame
- 1x W perf: polestar bridge took 50+ ms in one frame
- 1x W perf: panel 1 s tick took 50+ ms in one frame
- 1x W perf: observe: BAG_UPDATE_DELAYED took 50+ ms in one frame
- 1x W panel: forbidden: UNKNOWN()
- 1x W perf: panel draw took 50+ ms in one frame

Files: `Scoutmaster-Khevin-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
