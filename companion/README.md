# OnBoard Companion

A free, optional Windows app for the OnBoard addon. It sends the reports you make in game (the report horn,
**Report bug** and **Suggest** in OnBoard's Options) to this page's issues, so you don't need a GitHub account.

## Download

**[OnBoardCompanion.exe](OnBoardCompanion.exe?raw=true)** (Windows 10/11, 7 MB). Version 0.1.0.
SHA-256: `00c84f31e7a8a7f8f6e872b3c11f564f7a8a16dde7f267a37908e99b402feddf`

1. Download it and put it anywhere (for example your Documents folder), then double-click it.
2. Windows may say "Windows protected your PC" because the app isn't code-signed yet: click **More info**, then **Run anyway**.
3. A small window says it's running, and a gold horn appears in the system tray (bottom right, maybe under the ^ arrow).
4. In game, `/reload` once. OnBoard's panel shows a lit horn at the bottom right when it sees the app.

## What it does

- After each `/reload` or logout, WoW saves OnBoard's file. The app reads your reports from it and sends them.
- It writes a small helper addon, `Interface\AddOns\OnBoard_Companion`, so OnBoard knows the app is installed and which reports went out.
- It brings OnBoard's latest quest-data fixes between addon updates.
- It never touches the game itself: no memory reading, no clicking, no automation.

## What it sends

Only what's in the report: what's wrong and your text, the quest or item, the zone and spot, your level, race, class and faction, OnBoard's version, and up to three OnBoard error lines. **No character, account or realm names.** Reports become public issues on this page.

## Settings

Right-click the tray horn: Send reports now, Open log, Open settings file (set `wowPath` if your WoW folder isn't found), Start with Windows (on by default), Quit.
Files: `%LOCALAPPDATA%\OnBoardCompanion`. To remove it: Quit, untick Start with Windows first, delete the exe and that folder.

Source code (GPLv3) is part of the OnBoard addon.
