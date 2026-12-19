# ray-sublime's official extensions

The extensions published by the makers of
[ray-sublime](https://github.com/ray-language/ray-sublime-releases), each a
folder of this repository. Install them from the editor: app menu →
Extensions… → *Browse*, which reads the
[extension index](https://github.com/ray-language/ray-sublime-extensions).

| Extension | What it does | Its program |
|---|---|---|
| [`rayala.prettier`](rayala.prettier/) | Formats JavaScript, TypeScript, CSS, HTML, JSON, YAML, Markdown and GraphQL with Prettier, the project's own when it has one | none: `npx prettier`, which must be installed |
| [`rayala.black`](rayala.black/) | Formats Python with Black, following the project's `pyproject.toml` | none: `black`, which must be on the `PATH` |
| [`rayala.github`](rayala.github/) | The open folder's GitHub repository for the day's small things: the branch's pull request and checks, your pull requests, reviews and issues, links to open or copy, a pull request checked out, permalinks, the branch's checks in the status bar, and the same for the agent | `server/github.ray`, raylang with the `net` package (`server/ray.toml`) |
| [`rayala.raylang`](rayala.raylang/) | What `ray lsp` does not do: the project's tests in a panel, run and stopped from the editor, failures as problems where they happened; the index's packages added and removed; the documentation of a symbol or a module in a sheet | `server/raylang.ray`, raylang, std only |
| [`rayala.sql`](rayala.sql/) | Browse and query PostgreSQL and MySQL: connections kept in the keychain, a schema panel, query sheets paged and sorted by the server (read-only by default), the schema and read-only queries for the agent | `server/sql.ray`, raylang with the `db` package (`server/ray.toml`) |
| [`rayala.csv`](rayala.csv/) | A CSV or TSV file as a table beside its text: sorted by a column, paged, and filtered by what is written over it | `server/csv.ray`, raylang, std only |
| [`rayala.tasks`](rayala.tasks/) | The folder's tasks in a panel (Makefile targets, package.json scripts, ray's commands): run one, its lines in the Output panel, stop it from the status bar, its whole output in a buffer | `server/tasks.ray`, raylang, std only |
| [`rayala.todotree`](rayala.todotree/) | The project's TODO, FIXME, HACK and XXX notes in a panel, by file; follows `.gitignore`, keeps up with saves, lists them for the agent | `server/todotree.ray`, raylang, std only |
| [`rayala.http`](rayala.http/) | Requests written in a `.http` file, sent from the editor: variables, secrets kept in the keychain, the response's body in a buffer with JSON laid out | `server/http.ray`, raylang with the `net` package (`server/ray.toml`) |
| [`rayala.jsontree`](rayala.jsontree/) | The JSON or YAML document the caret is in as a tree; a node clicked goes to it; the path of a key (`servers[2].host`) on hover and, for the caret, in the status bar, to copy | `server/jsontree.ray`, raylang, std only |
| [`rayala.toolbox`](rayala.toolbox/) | A color under the pointer shown and written as hex, `rgb()` and `hsl()`, and converted at the caret; a panel where a regular expression is tried against the selection or the file, its matches marked in the editor | `server/toolbox.ray`, raylang, std only; `ui/regex.html` |
| [`rayala.docker`](rayala.docker/) | Docker in a column of its own: containers, Compose projects, images, volumes and networks; start, stop, restart, a shell, logs in a buffer or followed in the Output panel, inspect, run, pull, a Compose project down, prune, remove (asked twice) | `server/docker.ray`, raylang, std only; runs the `docker` command line |
| [`rayala.redis`](rayala.redis/) | Browse Redis: connections kept in the keychain, the keys in a panel grouped by prefix, a key's value as a table, a console for commands (read-only by default), reading tools for the agent | `server/redis.ray`, raylang with the `net` package (`server/ray.toml`) |
| [`rayala.mdpreview`](rayala.mdpreview/) | A Markdown file drawn beside its text as it is typed, with Mermaid diagrams and KaTeX formulas; each engine downloaded once when first needed, a fixed version checked against its SHA-256, and run inside the page's frame | `server/mdpreview.ray`, raylang with the `net` package (`server/ray.toml`); `ui/preview.html` |
| [`rayala.lint`](rayala.lint/) | Shell scripts checked by ShellCheck and Python files by Ruff as they are typed, their findings as the file's problems; Ruff's safe fixes on command. The linters are the reader's to install | `server/lint.ray`, raylang, std only |
| [`rayala.spell`](rayala.spell/) | Beside the editor's own spelling checker, in prose files: the words of a word list offered as they are typed, and the ones close to a word that is not in it on hover | `server/spell.ray`, raylang, std only |
| [`rayala.sqlite`](rayala.sqlite/) | Browse and query SQLite databases: a schema panel in the explorer, table sheets paged and sorted by the service, query sheets, a chart in a web sheet, read-only tools for the agent and a dynamic `@sqlite` | `server/sqlite.ray`, raylang with the `db` package (`server/ray.toml`) |

The small extensions to learn from are in [`examples/`](examples/).

## How they are built and published

A service written in raylang (`server/*.ray`) is built for the six platforms
the editor runs on by `.github/workflows/build.yml`, and each extension is
zipped once per platform by `tools/pack_extension.sh`. Pushing a tag
`<id>-<version>` — the id and the version its `extension.json` says — builds
that extension and makes the zips, its icon and its README a release of this
repository. Its entry in the index then names those files, with their sizes
and SHA-256, in a pull request there; the index checks every zip again
before it takes the entry.

## Where the sources come from

They are written and tested with the editor, whose repository is not
public; this one is a copy of its `extensions/` folder, brought up to date
when an extension changes. A README's *Building and testing* section names
the editor's tests and helpers, which are not here. Issues and suggestions
are welcome in this repository.

## Writing your own

Start from the
[extension template](https://github.com/ray-language/ray-sublime-extension-template),
which carries the editor's documentation for extension authors.

## License

MIT, see [LICENSE](LICENSE).
