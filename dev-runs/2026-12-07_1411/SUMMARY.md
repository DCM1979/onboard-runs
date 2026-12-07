# Dev run 2026-12-07 14:11 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 4 | 1.1 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 7 | 1.4 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 77.3 h |
| Tony | Troll Priest | 6 | 1.1 h |
| Pointibit | Tauren Warrior | 5 | 0.6 h |
| Obey | Orc Hunter | 9 | 5.0 h |
| Worldsworst | Scourge Rogue | 6 | 1.1 h |

## Guide steps

701 steps in the log, 52 new since the last dev run.
New steps: estimated 8193 s, took 40320 s (492% of estimate), 1286676 XP. Levels 60 to 60.
By kind: turnin 32, objective 11, pickup 5, service 4

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-06 16:40 | Zarzu | turnin | 6135 | 1423 | 203 s | 6628 s |
| 2026-12-06 16:34 | Zarzu | objective | 5168 | 1422 | 434 s | 6841 s |
| 2026-12-06 16:42 | Zarzu | turnin | 5845 | 1423 | 667 s | 6012 s |
| 2026-12-06 16:07 | Zarzu | service | -4289210 | 1458 | 82 s | 3876 s |
| 2026-12-06 20:52 | Zarzu | objective | 5721 | 1423 | 292 s | 2657 s |
| 2026-12-06 17:41 | Zarzu | objective | 5263 | 1423 | 772 s | 2752 s |
| 2026-12-06 17:38 | Zarzu | objective | 6163 | 1423 | 355 s | 2211 s |
| 2026-12-06 15:02 | Zarzu | turnin | 5181 | 1423 | 296 s | 1319 s |
| 2026-12-06 14:59 | Zarzu | objective | 5845 | 1423 | 520 s | 1168 s |
| 2026-12-06 14:16 | Zarzu | turnin | 5542 | 1423 | 203 s | 812 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 9 warnings, 391 info.

Top problems:

- 6x W perf: panel draw took 50+ ms in one frame
- 2x W panel: forbidden: UNKNOWN()
- 1x W perf: panel draw took 200+ ms in one frame
- 1x W perf: panel draw took 100+ ms in one frame

Files: `Tony-Thetouched-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
