# Dev run 2026-12-20 14:11 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 8 | 2.4 h |
| Dromos | Orc Shaman | 8 | 2.6 h |
| Scoutmaster | Scourge Paladin | 13 | 4.8 h |
| Burnt | Tauren Druid | 10 | 3.1 h |
| Zarzu | Orc Mage | 60 | 155.8 h |
| Worldsworst | Scourge Rogue | 9 | 2.2 h |
| Pointibit | Tauren Warrior | 9 | 1.8 h |
| Obey | Orc Hunter | 15 | 9.3 h |
| Tony | Troll Priest | 9 | 2.1 h |

## Guide steps

1000 steps in the log, 2 new since the last dev run.
New steps: estimated 10 s, took 320 s (3200% of estimate), 6300 XP. Levels 60 to 60.
By kind: turnin 2

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-19 14:13 | Zarzu | turnin | 96088 | 1434 | 5 s | 303 s |
| 2026-12-19 17:04 | Zarzu | turnin | 5582 | 1423 | 5 s | 17 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 31 warnings, 369 info.

Top problems:

- 19x W perf: char: select took 50+ ms in one frame
- 8x W perf: panel draw took 50+ ms in one frame
- 5x W perf: planner slice took 50+ ms in one frame
- 3x W perf: char: select took 100+ ms in one frame
- 2x W perf: char: refresh took 50+ ms in one frame
- 2x W perf: observe: BAG_UPDATE_DELAYED took 50+ ms in one frame
- 1x W perf: char: select took 200+ ms in one frame
- 1x W perf: dungeon mode holder took 50+ ms in one frame
- 1x W perf: observe: ZONE_CHANGED_NEW_AREA took 50+ ms in one frame
- 1x W perf: panel 1 s tick took 50+ ms in one frame

Files: `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
