# Dev run 2026-12-18 14:11 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 8 | 2.4 h |
| Dromos | Orc Shaman | 8 | 2.6 h |
| Scoutmaster | Scourge Paladin | 13 | 4.8 h |
| Burnt | Tauren Druid | 10 | 3.1 h |
| Zarzu | Orc Mage | 60 | 144.2 h |
| Tony | Troll Priest | 9 | 2.1 h |
| Pointibit | Tauren Warrior | 6 | 0.9 h |
| Obey | Orc Hunter | 15 | 9.3 h |
| Worldsworst | Scourge Rogue | 9 | 2.2 h |

## Guide steps

1000 steps in the log, 162 new since the last dev run.
New steps: estimated 19116 s, took 2549436 s (13337% of estimate), 90980 XP. Levels 5 to 15.
By kind: turnin 72, pickup 48, objective 37, service 5

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-17 17:20 | Obey | objective | 869 | 1413 | 353 s | 848074 s |
| 2026-12-17 20:12 | Scoutmaster | objective | 370 | 1420 | 392 s | 570688 s |
| 2026-12-17 23:30 | Namtaru | pickup | 96822 | 1411 | 61 s | 555559 s |
| 2026-12-17 23:29 | Namtaru | service | -3 | 1411 | 25 s | 212281 s |
| 2026-12-17 20:03 | Scoutmaster | pickup | 96895 | 1420 | 5 s | 199880 s |
| 2026-12-16 20:43 | Tony | objective | 96821 | 1411 | 494 s | 86714 s |
| 2026-12-18 03:34 | Scoutmaster | objective | 97558 | 1420 | 444 s | 23740 s |
| 2026-12-17 15:15 | Burnt | objective | 766 | 1412 | 246 s | 9585 s |
| 2026-12-17 19:49 | Obey | objective | 903 | 1413 | 494 s | 8872 s |
| 2026-12-17 14:48 | Burnt | objective | 748 | 1412 | 255 s | 8270 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 5 warnings, 395 info.

Top problems:

- 3x W perf: panel draw took 50+ ms in one frame
- 1x W perf: planner slice took 50+ ms in one frame
- 1x W marker: a raid marker asked 3 s ago is still not on nameplate1 (in group: true); drawing OnBoard's own

Files: `Burnt-Gatherer-OnBoard.lua`, `Namtaru-Blooddrinker-OnBoard.lua`, `Obey-Thepet-OnBoard.lua`, `Pointibit-Whacker-OnBoard.lua`, `Scoutmaster-Khevin-OnBoard.lua`, `Tony-Thetouched-OnBoard.lua`, `Worldsworst-Assassin-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
