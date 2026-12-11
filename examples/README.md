# Example extensions

Small extensions to learn from, each showing a part of the API. They are
published in the extension index too, though their builds are not made by
this repository's workflow.

Each one is installed by copying its folder into ray-sublime's `Extensions/`
(app menu → Extensions… → Open Extensions Folder). A program written in
raylang is built with `ray build --native` in its `server/` folder, and goes
to `bin/<os>-<arch>/`, where its `extension.json` looks for it.

| Extension | What it shows | Its program |
|---|---|---|
| [`rayala.hello`](rayala.hello/) | Everything declarative: a language with its syntax and language server, an MCP tool, a setting, a mention, a palette command | `server/*.ray`, raylang |
| [`rayala.wordcount`](rayala.wordcount/) | A service: a command (also in a tab's menu), the save event, a tool for the agent, and the status bar | `server/wordcount.ray`, raylang |
| [`rayala.todos`](rayala.todos/) | A service: a command (also in the editor's menu), the save event, problems, a tool, and a dynamic `@todos` | `service.js`, Node |

The protocol a service speaks, and the guide for authors, are in the
[extension template](https://github.com/ray-language/ray-sublime-extension-template)'s
`docs/ray-sublime/`.
