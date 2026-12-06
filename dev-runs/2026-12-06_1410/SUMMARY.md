# Dev run 2026-12-06 14:10 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 4 | 1.1 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 7 | 1.4 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 69.2 h |
| Worldsworst | Scourge Rogue | 6 | 1.1 h |
| Pointibit | Tauren Warrior | 5 | 0.6 h |
| Obey | Orc Hunter | 9 | 5.0 h |
| Tony | Troll Priest | 6 | 1.0 h |

## Guide steps

649 steps in the log, 81 new since the last dev run.
New steps: estimated 16548 s, took 26426 s (160% of estimate), 738906 XP. Levels 1 to 60.
By kind: turnin 32, pickup 23, objective 17, service 9

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-05 23:30 | Zarzu | objective | 5544 | 1423 | 171 s | 2743 s |
| 2026-12-05 21:48 | Zarzu | objective | 6026 | 1423 | 172 s | 2377 s |
| 2026-12-05 21:45 | Zarzu | objective | 5211 | 1423 | 159 s | 2134 s |
| 2026-12-05 23:22 | Zarzu | objective | 5543 | 1423 | 387 s | 2095 s |
| 2026-12-05 20:50 | Zarzu | objective | 5461 | 1417 | 169 s | 1291 s |
| 2026-12-05 19:54 | Tony | objective | 818 | 1411 | 241 s | 1181 s |
| 2026-12-06 13:06 | Zarzu | objective | 6133 | 1423 | 393 s | 1236 s |
| 2026-12-05 22:19 | Zarzu | objective | 6041 | 1423 | 196 s | 937 s |
| 2026-12-05 17:20 | Zarzu | service | -309140 | 1435 | 1899 s | 2428 s |
| 2026-12-05 19:18 | Tony | turnin | 4402 | 1411 | 18 s | 529 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 3 warnings, 397 info.

Top problems:

- 2x W panel: forbidden: UNKNOWN()
- 1x W perf: panel draw took 50+ ms in one frame

Files: `Tony-Thetouched-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
