# TODO Tree

The notes left in the project's files — `TODO`, `FIXME`, `HACK`, `XXX` — in
a panel of the explorer.

- **The TODOs panel:** each file with notes and how many; under it, each
  note with its line. A note clicked opens the file there.
- **Which files:** the ones git knows and does not ignore (so `.gitignore`
  is followed); in a folder that is not a repository, every file a few levels
  deep, without hidden folders and the usual build ones. Lock files, minified
  files, source maps, files over 1 MB and files that are not text are left
  out.
- **What counts:** the word in capitals, standing alone: `TODO:`,
  `FIXME(ana)`, `// XXX later`, but not `TODOS` or `my_TODO_list`. A line's
  first one is its note.
- **Keeping up:** a file saved is read again. *TODO Tree: Refresh* reads
  everything again (after a checkout, or a pull).
- **For the agent:** `todo_list`, the notes as `file:line: text`, optionally
  only under a path.

## Settings

| Setting | Default | |
|---|---|---|
| `todotree.tags` | `TODO, FIXME, HACK, XXX` | The words that mark a note, separated by commas. |

## Building and testing

The service is `server/todotree.ray`, with nothing but the standard library;
`make example-extension` builds it. Its test is `todo_tree_…` in
`tests/example_services_test.ray`.
