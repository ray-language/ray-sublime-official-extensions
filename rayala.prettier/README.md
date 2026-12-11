# Prettier

Formats with [Prettier](https://prettier.io) when you run *Format Document*,
and on save with `lsp_format_on_save`: JavaScript and TypeScript (with JSX),
CSS, SCSS and Less, HTML and Vue, JSON, YAML, Markdown and GraphQL.

It runs `npx --no-install prettier --stdin-filepath <file>` in the open folder,
so:

- the project's own Prettier (`node_modules/.bin`) is used when it has one,
  and a global one (`npm install -g prettier`) otherwise; nothing is
  downloaded;
- the project's `.prettierrc` and `.prettierignore` apply, found from the
  file's path;
- it needs Node.js (`npx`) on your `PATH`.

Where no Prettier is found, *Format Document* says so and leaves the file as
it was. A file this extension formats is formatted by it and not by its
language server: uninstall it, or turn it off, to go back to the server's
formatting.

Like every formatter, it runs only in a trusted folder, and has 10 s.
