# Color & Regex Tools

Two small tools: what a color is, and what a regular expression matches.

## Colors

- **On hover:** the pointer rested on a color shows a sample of it and the
  same color written the three ways: `#ff8800`, `rgb(255, 136, 0)`,
  `hsl(32, 100%, 50%)`. A see-through one is shown over a chequered ground.
- **Convert:** *Color: Convert at the Caret* (also in the editor's menu)
  offers the other two ways to write the color the caret is in, and
  replaces it with the one chosen.
- **What counts as a color:** `#rgb`, `#rgba`, `#rrggbb`, `#rrggbbaa`,
  `rgb()`, `rgba()`, `hsl()` and `hsla()`, with commas or spaces and an
  alpha after a comma or a `/`. Not the named ones (`red`, `rebeccapurple`),
  nor `hwb()`, `lab()`, `oklch()` and the like.
- **Where:** stylesheets, markup, scripts, JSON, YAML, TOML, Markdown,
  themes and a few more by their ending (the list is in `extension.json`).

The sample needs ray-sublime 0.1.27; on 0.1.26 the hover is the text alone.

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
