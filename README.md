# OnBoard run reports

Leveling times shared by players of the OnBoard World of Warcraft addon.

**To share yours:** in game type `/onboard export` (or click OnBoard's stats bar), press Ctrl+C, then
[open a run report](../../issues/new?template=run-report.yml) and paste it. A bot checks the report,
saves it under `reports/`, and updates [TIMES.md](TIMES.md) and the [leaderboards](LEADERBOARDS.md)
(fastest /played to 10, 20, ... 60, overall and per class, and fastest single levels).

Reports are anonymous (a random run id) unless you exported with `/onboard export named`, which puts your
character name on the leaderboards.
Pasting a newer report from the same character replaces the older one.

The leaderboards are also a website (GitHub Pages): turn it on once under Settings > Pages >
Deploy from a branch > main, /docs. The bot rebuilds docs/index.html with every accepted report.

**Bugs and ideas** go in the same repo: [report a bug](../../issues/new?template=bug.yml) or
[request a feature](../../issues/new?template=feature-request.yml). OnBoard's settings have a button that copies the link
and your version info. The bot never touches these; only run reports are processed and closed.
