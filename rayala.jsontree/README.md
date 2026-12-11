# JSON / YAML Explorer

The JSON or YAML document you are in, as a tree, and the path of any key in
it.

- **The JSON / YAML panel:** the document the caret is in: its keys, and
  beside each its value, how many an array holds, or an object's first
  value (which is what tells the items of a list apart). A node clicked
  takes the caret to it. The panel follows the caret from one JSON or YAML
  file to another, keeps what it shows while the caret is in any other
  file, and keeps up as the file is edited.
- **The path on hover:** the pointer rested on a key or a value shows its
  path, `servers[2].host`, and what it is (`object, 3 keys`). A key that is
  not a plain word is written `["like this"]`.
- **The path at the caret:** in the status bar while the caret is in a JSON
  or YAML file. Clicked (or *JSON Explorer: Path at the Caret*, also in the
  editor's menu), it is shown whole with its value, with *Copy*.
- **Which files:** `.json`, `.jsonc`, `.json5`, `.geojson`, `.webmanifest`,
  `.code-workspace`, the `.sublime-*` settings files, `.yaml` and `.yml`,
  and whatever the editor has as JSON or YAML. Up to 4 MB.

## What it reads

- **JSON** with `//` and `/* */` comments and a comma before a closing
  bracket let through. At the first thing it cannot read it stops: the tree
  shows what came before, under a line that says where and why.
- **YAML** as written by hand: block mappings and sequences, flow ones
  (`[a, b]`, `{a: 1}`) that fit on one line, block scalars (`|`, `>`),
  quoted keys, comments, several documents (then the top is the list of
  them). Anchors and tags are left out of what is shown; an alias is shown
  as its name and is not followed. A flow collection over several lines is
  shown as one value, and a `? ` key is not read.

## Building and testing

The service is `server/jsontree.ray`, with nothing but the standard library;
`make example-extension` builds it. Its test is `json_explorer_…` in
`tests/example_services_test.ray`.
