# raylang Toolkit

What the raylang language server does not do. Completion, hover, go to
definition, formatting and problems already come from `ray lsp`, which
ray-sublime runs by itself; this adds the project around the code.

- **The raylang panel** (in the explorer, in a folder with a `ray.toml`):
  - **Tests:** every `@test` function, by file, each with how it last went.
    *▶ Run all tests* and, under a file, *▶ Run this file*. A test clicked
    takes you to it, or to the line where it failed.
  - **Packages:** the `[dependencies]` of `ray.toml`, and *＋ Add package…*.
  - **Look up a symbol…**
- **Running tests:** *raylang: Run All Tests*, *Run Tests in File*, and
  *Run Test at the Caret* (also in the editor's menu on `.ray` files). While
  they run there is a progress item in the status bar whose × stops them
  (or *raylang: Stop the Tests*). Afterwards: each failure is a problem on
  the line where it happened, and the status bar says `✓ 12 tests` or
  `✗ 2 of 12 tests failed`; clicked, it runs them all again.
- **Packages:** *raylang: Add Package…* lists the public index (`ray search`)
  and adds the one chosen (`ray add`); *Remove Package…* takes one out
  (`ray remove`).
- **Documentation:** *raylang: Look Up Symbol…* (the selection is offered)
  opens a sheet with what `ray mcp` says about a symbol (`json.parse`) or a
  whole module (`std/json`), the project's own modules and packages
  included. The sheet has a field to look up another.

## Settings

| Setting | Default | |
|---|---|---|
| `raylang.test_command` | `ray test ${file} ${filter}` | How tests are run, in the open folder. Split at spaces; `${file}` is the test file (empty for all), `${filter}` the test's name (empty for a whole file); a word left empty is dropped. A project with a target of its own: `make test FILTER=${file}`. |
| `raylang.test_on_save` | `false` | Run a test file's tests when it is saved. |

## What it needs

`ray` on your `PATH`. The tests' outcome is read from what `ray test` writes
(`ok name (1 ms)`, `FAIL name`, `at module:line:column`), so a command of
your own must end up writing the same.

## Building and testing

The service is `server/raylang.ray`, with nothing but the standard library;
`make example-extension` builds it. Its test
(`tests/example_services_test.ray`, `raylang_toolkit_…`) makes a small
project and runs its tests with the real `ray test`.
