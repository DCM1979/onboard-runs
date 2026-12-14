# Dev run 2026-12-14 14:12 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 8 | 2.3 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 10 | 2.5 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 134.5 h |
| Worldsworst | Scourge Rogue | 6 | 1.1 h |
| Pointibit | Tauren Warrior | 6 | 0.9 h |
| Obey | Orc Hunter | 13 | 8.1 h |
| Tony | Troll Priest | 6 | 1.1 h |

## Guide steps

992 steps in the log, 29 new since the last dev run.
New steps: estimated 2126 s, took 172793 s (8128% of estimate), 243390 XP. Levels 60 to 60.
By kind: pickup 13, turnin 9, service 5, objective 2

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-13 18:14 | Zarzu | objective | 90789 | 1447 | 843 s | 141474 s |
| 2026-12-13 22:13 | Zarzu | pickup | 92066 | 1447 | 5 s | 14253 s |
| 2026-12-13 22:08 | Zarzu | objective | 9364 | 1447 | 465 s | 13921 s |
| 2026-12-13 16:01 | Zarzu | service | -4 | 1454 | 25 s | 1121 s |
| 2026-12-13 16:54 | Zarzu | service | -4 | 1454 | 25 s | 820 s |
| 2026-12-13 23:25 | Zarzu | turnin | 8367 | 1454 | 5 s | 723 s |
| 2026-12-14 00:47 | Zarzu | turnin | 5582 | 1423 | 5 s | 47 s |
| 2026-12-13 22:10 | Zarzu | turnin | 9364 | 1447 | 87 s | 106 s |
| 2026-12-13 22:14 | Zarzu | turnin | 86799 | 1447 | 5 s | 17 s |
| 2026-12-13 16:01 | Zarzu | pickup | 98325 | 1418 | 5 s | 1 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 18 warnings, 382 info.

Top problems:

- 23x W perf: panel draw took 50+ ms in one frame
- 4x W recorder: Interface/AddOns/OnBoard/Recorder.lua:33: attempt to index local 'guid' (a secret string value, while execution tainted by 'OnBoard')
- 1x W perf: planner slice took 50+ ms in one frame
- 1x W perf: observe: ZONE_CHANGED_NEW_AREA took 50+ ms in one frame

Files: `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
