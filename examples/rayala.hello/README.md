# rayala.hello — an example extension

Everything an extension can contribute without code of its own running in the
editor (PLAN.md 9.4, F1), in one place:

| What | Where |
|---|---|
| A language, `.hello` files | `Hello.sublime-syntax` |
| Its language server: diagnostics, completion, hover | `server/hello_ls.ray`, built to `bin/<platform>-<arch>/hello-ls` |
| A tool for the agent, `greet` | `server/hello_mcp.ray`, built to `bin/<platform>-<arch>/hello-mcp` |
| A setting, `hello.greeting` | `extension.json` → `settings` |
| A mention, `@hello-guide` | `docs/guide.md` |
| A palette command, *Hello: Two Columns* | `extension.json` → `commands` |

## Trying it

    make example-extension     # builds the two servers for this machine
    cp -R examples/extensions/rayala.hello ~/.config/ray-sublime/Extensions/

then open ray-sublime's Extensions sheet (app menu → Extensions…).

The servers are raylang programs compiled with `ray build --native`: one binary
per platform, named in `extension.json` by `platform()-arch()`, the key
`std/update` uses.
