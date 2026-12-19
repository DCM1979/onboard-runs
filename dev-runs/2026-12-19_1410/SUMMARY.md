# Dev run 2026-12-19 14:10 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 8 | 2.4 h |
| Dromos | Orc Shaman | 8 | 2.6 h |
| Scoutmaster | Scourge Paladin | 13 | 4.8 h |
| Burnt | Tauren Druid | 10 | 3.1 h |
| Zarzu | Orc Mage | 60 | 146.2 h |
| Tony | Troll Priest | 9 | 2.1 h |
| Pointibit | Tauren Warrior | 9 | 1.8 h |
| Obey | Orc Hunter | 15 | 9.3 h |
| Worldsworst | Scourge Rogue | 9 | 2.2 h |

## Guide steps

1000 steps in the log, 24 new since the last dev run.
New steps: estimated 2310 s, took 991758 s (42933% of estimate), 11435 XP. Levels 6 to 9.
By kind: turnin 11, objective 8, pickup 5

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-19 03:54 | Pointibit | objective | 771 | 1412 | 239 s | 488157 s |
| 2026-12-19 03:32 | Pointibit | objective | 748 | 1412 | 288 s | 486848 s |
| 2026-12-19 03:22 | Pointibit | objective | 766 | 1412 | 180 s | 12224 s |
| 2026-12-19 03:55 | Pointibit | turnin | 99411 | 1412 | 5 s | 2076 s |
| 2026-12-19 03:56 | Pointibit | turnin | 766 | 1412 | 5 s | 1199 s |
| 2026-12-19 04:04 | Pointibit | pickup | 749 | 1412 | 46 s | 446 s |
| 2026-12-19 03:41 | Pointibit | objective | 745 | 1412 | 221 s | 331 s |
| 2026-12-19 03:43 | Pointibit | pickup | 98430 | 1412 | 34 s | 118 s |
| 2026-12-19 03:57 | Pointibit | turnin | 748 | 1412 | 14 s | 26 s |
| 2026-12-19 03:56 | Pointibit | turnin | 745 | 1412 | 5 s | 9 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 7 warnings, 393 info.

Top problems:

- 4x W perf: panel draw took 50+ ms in one frame
- 1x W perf: char: prewarm took 50+ ms in one frame
- 1x W perf: char: select took 200+ ms in one frame
- 1x W panel: forbidden: UNKNOWN()
- 1x W perf: panel draw took 100+ ms in one frame

Files: `Pointibit-Whacker-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
