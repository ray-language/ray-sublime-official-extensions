# Linters: ShellCheck & Ruff

Shell scripts checked by [ShellCheck](https://www.shellcheck.net) and
Python files by [Ruff](https://docs.astral.sh/ruff/), as you type.

- **What is checked:** `.sh` and `.bash` files with ShellCheck; `.py` and
  `.pyi` files with Ruff. (`.zsh` is not: ShellCheck does not read zsh.)
- **When:** when the file is opened, when it is saved and, a moment after
  each change, the text as it is in the editor, saved or not.
- **What you see:** each finding underlined where it is and listed with the
  file's problems, with its code (`SC2086: Double quote to prevent
  globbing…`, `F401: os imported but unused`). ShellCheck's levels are
  kept (error, warning, info, style); for Ruff, what does not parse is an
  error and a broken rule a warning.
- **Ruff: Apply the Safe Fixes** (palette, or the editor's menu on a Python
  file) replaces the text with the one `ruff check --fix` gives back, as
  one step that undo takes back.
- **Linters: Check This File** checks now, and tries again a linter that
  could not be run.
- **Configuration is the linters' own:** Ruff reads the project's
  `pyproject.toml` or `ruff.toml`, ShellCheck its `.shellcheckrc` and the
  `# shellcheck` comments.

## The linters are yours to install

Neither comes with the extension: `brew install shellcheck ruff`,
`apt install shellcheck`, `pip install ruff`… One that is not found is said
once in the Output panel, with the setting that says where it is, and is
not tried again until that setting changes or you ask.

## Settings

| Setting | Default | |
|---|---|---|
| `lint.on_change` | `true` | Check a moment after each change; off, only on open and save. |
| `lint.shellcheck_command` | `shellcheck` | The program, and arguments before every other, separated by spaces. |
| `lint.ruff_command` | `ruff` | The same for Ruff: `uvx ruff`, `.venv/bin/ruff`. |

## Limits

- A file that was already open when the editor started is checked when the
  caret is first in it, or on its next change.
- The first 500 findings of a file are shown.
- A path with a space in it cannot be written in the two command settings.

## Building and testing

The service is `server/lint.ray`, with nothing but the standard library;
`make example-extension` builds it. Its test is `linters_mark_…` in
`tests/example_services_test.ray`, with stand-ins for the two programs
(`tools/fake_linters.py`).
