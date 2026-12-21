# Regex Tools

What a regular expression matches, tried as you write it.

Colors used to be here too. Since ray-sublime 0.1.35 the editor has them
itself — a swatch before each color, a picker, and every CSS way of writing
one, `oklch()` and the rest included — so this extension keeps to regular
expressions, and needs that version.

## Regex

The **Regex** panel of the explorer: write an expression and it is tried
against the selection, or against the whole file when nothing is selected,
as you type and as the caret moves.

- **Matches:** how many, and each with its line and column and its groups
  (by name when they have one). A match clicked is selected in the editor.
- **In the editor:** what matches is marked in the file; *mark in the
  editor* turns that off.
- **Flags:** ignore case, multiline (on at first), dot all.
- **The expressions are JavaScript's.** Up to 2 000 matches, the first 200
  listed; of a long file, its first 200 000 characters.
- **A caution:** the matching runs in the window. It gives up between
  matches when it is taking long, but one match that never ends — nested
  repeats that fail, like `(a+)+$` against a long run of `a` — cannot be
  stopped, and holds the window until it does.

## Building and testing

The service is `server/toolbox.ray`, with nothing but the standard library;
`make example-extension` builds it. Its tests are `color_and_regex_tools_…`
in `tests/example_services_test.ray` and, for the page,
`tests/toolbox_regex_browser_test.ray`.
