# Dev run 2026-12-05 14:10 UTC

## Characters

| Character | Race / class | Level | Tracked time |
|---|---|---|---|
| Namtaru | Orc Warlock | 4 | 1.1 h |
| Dromos | Orc Shaman | 5 | 0.6 h |
| Scoutmaster | Scourge Paladin | 7 | 1.4 h |
| Burnt | Tauren Druid | 5 | 0.9 h |
| Zarzu | Orc Mage | 60 | 58.3 h |
| Tony | Troll Priest | 1 | 0.0 h |
| Pointibit | Tauren Warrior | 5 | 0.6 h |
| Obey | Orc Hunter | 9 | 5.0 h |
| Worldsworst | Scourge Rogue | 6 | 1.1 h |

## Guide steps

568 steps in the log, 121 new since the last dev run.
New steps: estimated 28640 s, took 85339 s (298% of estimate), 1597219 XP. Levels 1 to 60.
By kind: turnin 49, objective 29, pickup 27, service 16

Slowest against estimate:

| When (UTC) | Who | Kind | Quest | Map | Estimate | Actual |
|---|---|---|---|---|---|---|
| 2026-12-05 13:11 | Zarzu | objective | 92169 | 2482 | 568 s | 31999 s |
| 2026-12-04 17:42 | Zarzu | objective | 93407 | 2482 | 699 s | 13290 s |
| 2026-12-04 16:48 | Zarzu | pickup | 8921 | 1446 | 5 s | 9974 s |
| 2026-12-04 17:33 | Zarzu | objective | 93584 | 2482 | 288 s | 2141 s |
| 2026-12-05 12:32 | Zarzu | service | -3 | 1454 | 25 s | 1606 s |
| 2026-12-04 23:44 | Zarzu | service | -309140 | 1435 | 2411 s | 3489 s |
| 2026-12-04 19:32 | Zarzu | objective | 96971 | 2482 | 358 s | 1284 s |
| 2026-12-04 17:41 | Zarzu | objective | 92017 | 2482 | 304 s | 1179 s |
| 2026-12-04 20:37 | Zarzu | turnin | 92011 | 2482 | 106 s | 904 s |
| 2026-12-04 19:48 | Zarzu | turnin | 92960 | 2482 | 42 s | 828 s |

## Diagnostic log

400 entries kept, 400 new: 0 errors, 11 warnings, 389 info.

Top problems:

- 4x W perf: planner slice took 50+ ms in one frame
- 4x W perf: panel 1 s tick took 50+ ms in one frame
- 1x W marker: a raid marker asked 3 s ago is still not on target (in group: true)
- 1x W bg: CHAT_MSG_MONSTER_YELL failed: Interface/AddOns/OnBoard/Battleground.lua:1506: attempt to index local 'message' (a secret string value, while execution tainted by 'OnBoard')
- 1x W perf: panel draw took 50+ ms in one frame

Files: `Obey-Thepet-OnBoard.lua`, `Pointibit-Whacker-OnBoard.lua`, `Worldsworst-Assassin-OnBoard.lua`, `Zarzu-Peltspitter-OnBoard.lua`, `account-OnBoard.lua`
