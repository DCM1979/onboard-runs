# Dev run 2026-12-10 14:10 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 4 | 1.1 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 7 | 1.4 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 94.0 h |
| Worldsworst | Scourge Rogue | 6 | 1.1 h |
| Pointibit | Tauren Warrior | 5 | 0.6 h |
| Obey | Orc Hunter | 13 | 8.1 h |
| Tony | Troll Priest | 6 | 1.1 h |

## Guide steps

810 steps in the log, 3 new since the last dev run.
New steps: estimated 2469 s, took 10988 s (445% of estimate), 150 XP. Levels 60 to 60.
By kind: service 3

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-10 03:33 | Zarzu | service | -9608161 | 1454 | 77 s | 9633 s |
| 2026-12-10 03:33 | Zarzu | service | -3000129 | 1454 | 25 s | 2 s |
| 2026-12-09 23:23 | Zarzu | service | -759181 | 1427 | 2367 s | 1353 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 27 warnings, 373 info.

Top problems:

- 80x W perf: panel draw took 100+ ms in one frame
- 20x W perf: panel draw took 50+ ms in one frame
- 9x W perf: panel draw took 200+ ms in one frame
- 1x W panel: forbidden: UNKNOWN()

Files: `Obey-Thepet-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
