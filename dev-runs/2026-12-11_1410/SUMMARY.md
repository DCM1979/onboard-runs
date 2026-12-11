# Dev run 2026-12-11 14:10 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 8 | 2.3 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 10 | 2.5 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 96.6 h |
| Worldsworst | Scourge Rogue | 6 | 1.1 h |
| Pointibit | Tauren Warrior | 5 | 0.6 h |
| Obey | Orc Hunter | 13 | 8.1 h |
| Tony | Troll Priest | 6 | 1.1 h |

## Guide steps

896 steps in the log, 86 new since the last dev run.
New steps: estimated 11314 s, took 492336 s (4352% of estimate), 291802 XP. Levels 4 to 60.
By kind: turnin 32, pickup 30, objective 16, service 8

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-11 12:11 | Namtaru | objective | 794 | 1411 | 360 s | 338124 s |
| 2026-12-10 22:54 | Zarzu | service | -9608161 | 1454 | 77 s | 69241 s |
| 2026-12-10 22:54 | Zarzu | service | -4289210 | 1454 | 44 s | 67524 s |
| 2026-12-11 00:19 | Zarzu | turnin | 5848 | 1423 | 720 s | 3797 s |
| 2026-12-11 05:37 | Scoutmaster | turnin | 426 | 1420 | 40 s | 1828 s |
| 2026-12-11 12:56 | Namtaru | objective | 817 | 1411 | 210 s | 1634 s |
| 2026-12-11 05:25 | Scoutmaster | objective | 365 | 1420 | 348 s | 1692 s |
| 2026-12-11 00:15 | Zarzu | turnin | 5466 | 1422 | 5 s | 922 s |
| 2026-12-11 05:20 | Scoutmaster | pickup | 99144 | 1420 | 126 s | 941 s |
| 2026-12-11 04:54 | Scoutmaster | objective | 375 | 1420 | 352 s | 683 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 1 warnings, 399 info.

Top problems:

- 1x W perf: panel draw took 50+ ms in one frame

Files: `Namtaru-Blooddrinker-OnBoard.lua`, `Scoutmaster-Khevin-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
