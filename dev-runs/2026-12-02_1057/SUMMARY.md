# Dev run 2026-12-02 10:57 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 4 | 1.1 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 7 | 1.4 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 42.2 h |
| Tony | Troll Priest | 1 | 0.0 h |
| Pointibit | Tauren Warrior | 1 | 0.0 h |
| Obey | Orc Hunter | 9 | 4.9 h |
| Worldsworst | Scourge Rogue | 1 | 0.0 h |

## Guide steps

425 steps in the log, 18 new since the last dev run.
New steps: estimated 3923 s, took 8668 s (221% of estimate), 412530 XP. Levels 60 to 60.
By kind: turnin 10, pickup 4, objective 3, service 1

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-02 02:12 | Zarzu | service | -309140 | 1435 | 2549 s | 6964 s |
| 2026-12-02 00:13 | Zarzu | objective | 97119 | 2482 | 461 s | 947 s |
| 2026-12-02 02:30 | Zarzu | turnin | 97006 | 1458 | 5 s | 85 s |
| 2026-12-02 02:28 | Zarzu | turnin | 97001 | 1458 | 56 s | 129 s |
| 2026-12-02 02:31 | Zarzu | turnin | 97007 | 1458 | 5 s | 59 s |
| 2026-12-01 23:39 | Zarzu | turnin | 93827 | 2482 | 5 s | 53 s |
| 2026-12-01 23:36 | Zarzu | turnin | 93617 | 2482 | 5 s | 25 s |
| 2026-12-01 23:32 | Zarzu | turnin | 96979 | 2482 | 5 s | 22 s |
| 2026-12-02 02:25 | Zarzu | turnin | 5342 | 1420 | 5 s | 11 s |
| 2026-12-02 02:18 | Zarzu | turnin | 5341 | 1420 | 5 s | 10 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 18 warnings, 382 info.

Top problems:

- 15x W perf: panel 1 s tick took 50+ ms in one frame
- 10x W perf: planner slice took 50+ ms in one frame
- 2x W perf: panel draw took 50+ ms in one frame

Files: `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
