# rayala.sqlite — an example extension

The project's SQLite databases, from the editor and for the agent. Everything
an extension's service can draw (PLAN.md 9.4, F3a and F3b), in one place:

| What | Where |
|---|---|
| A table sheet that `*.sqlite`, `*.db`, `*.sqlite3` and `*.db3` files open in, its rows paged and sorted by the service | `extension.json` → `sheets`, `ray/tableRows` |
| A schema panel in the explorer: databases → tables → columns; with none in the folder it says so, and one made or removed later is noticed; databases git ignores are listed too | `extension.json` → `panels` |
| A query sheet where a read-only statement is written and run, its rows under it | *SQLite: Run Query…* |
| A chart of a query, on the extension's own page | *SQLite: Chart…*, `ui/chart.html` |
| Two read-only tools for the agent, `sqlite_schema` and `sqlite_query` | `extension.json` → `tools` |
| A mention, `@sqlite`, with the schema | `extension.json` → `mentions` |
| A setting, `sqlite.row_limit` | `extension.json` → `settings` |
| A long statement in the status bar, with a × to cancel it | `ray/progress`, `ray/cancelProgress` |

What it runs is read-only: a statement runs under `PRAGMA query_only`.
`sample/shop.sqlite` is a small database to try it on.

## Trying it

    make example-extension     # builds the service for this machine
    cp -R extensions/rayala.sqlite ~/.config/ray-sublime/Extensions/

then open ray-sublime's Extensions sheet (app menu → Extensions…).

The service is a raylang program, `server/sqlite.ray`, a project of its own
since it needs the `db` package; it is compiled with `ray build --native`, one
binary per platform, named in `extension.json` by `platform()-arch()`.
