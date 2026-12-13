# Dev run 2026-12-13 14:10 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 8 | 2.3 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 10 | 2.5 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 123.7 h |
| Worldsworst | Scourge Rogue | 6 | 1.1 h |
| Pointibit | Tauren Warrior | 6 | 0.9 h |
| Obey | Orc Hunter | 13 | 8.1 h |
| Tony | Troll Priest | 6 | 1.1 h |

## Guide steps

963 steps in the log, 34 new since the last dev run.
New steps: estimated 1462 s, took 747380 s (51120% of estimate), 152733 XP. Levels 5 to 60.
By kind: service 14, pickup 11, turnin 8, objective 1

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-13 12:15 | Pointibit | turnin | 763 | 1412 | 119 s | 691843 s |
| 2026-12-12 16:43 | Zarzu | service | -4289470 | 1454 | 86 s | 43489 s |
| 2026-12-13 04:17 | Zarzu | turnin | 5582 | 1423 | 399 s | 5130 s |
| 2026-12-12 17:48 | Zarzu | service | -4289470 | 1456 | 25 s | 1786 s |
| 2026-12-12 17:13 | Zarzu | service | -4289470 | 1456 | 71 s | 1714 s |
| 2026-12-12 19:25 | Zarzu | service | -4289470 | 1454 | 98 s | 1599 s |
| 2026-12-13 04:10 | Zarzu | service | -4289470 | 1454 | 69 s | 823 s |
| 2026-12-12 17:18 | Zarzu | service | -3000197 | 1456 | 25 s | 248 s |
| 2026-12-13 12:24 | Pointibit | service | -4011869 | 1456 | 25 s | 188 s |
| 2026-12-13 12:16 | Pointibit | service | -1 | 1412 | 25 s | 111 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 13 warnings, 387 info.

Top problems:

- 7x W perf: panel draw took 50+ ms in one frame
- 2x W perf: char: select took 100+ ms in one frame
- 1x W perf: char: select took 50+ ms in one frame
- 1x W bg: CHAT_MSG_MONSTER_YELL failed: Interface/AddOns/OnBoard/Battleground.lua:1940: attempt to index local 'message' (a secret string value, while execution tainted by 'OnBoard')
- 1x W panel: blocked in combat: Frame:StopMovingOrSizing()
- 1x W panel: blocked in combat: Frame:ClearAllPoints()
- 1x W panel: blocked in combat: Frame:SetPoint()

Files: `Dromos-Thunderstick-OnBoard.lua`, `Pointibit-Whacker-OnBoard.lua`, `Worldsworst-Assassin-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
