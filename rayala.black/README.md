# Black

Formats Python (`.py`, `.pyi`) with [Black](https://black.readthedocs.io) when
you run *Format Document*, and on save with `lsp_format_on_save`.

It runs `black --quiet --stdin-filename <file> -` in the open folder, so the
project's `pyproject.toml` (`[tool.black]`: line length, target versions,
excludes) applies. Black must be on your `PATH`: `pipx install black`,
`uv tool install black` or `pip install black`. A Black inside a project's
virtual environment is not found unless that environment's `bin` is on the
`PATH` the editor sees.

Where Black is missing, or the file has a syntax error Black cannot parse,
*Format Document* says so and leaves the file as it was.

Like every formatter, it runs only in a trusted folder, and has 10 s.
