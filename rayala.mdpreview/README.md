# Markdown Preview+

A Markdown file drawn beside its text, with diagrams and formulas.

- **Open it:** *Markdown Preview+: Open the Preview*, from the palette or
  the menu of a `.md`, `.markdown` or `.mdx` file. It opens in a sheet of
  its own; put it beside the text with the layout you like.
- **As you type:** it shows the editor's text, saved or not, and is drawn
  again when it changes, staying where it was scrolled to.
- **Diagrams:** a fenced block marked `mermaid` is drawn by Mermaid; what
  it cannot read is shown as it was written, with Mermaid's reason.
- **Formulas:** `$…$` in a line, `$$…$$` or a fenced block marked `math` on
  their own, drawn by KaTeX as MathML. `$5 and $6` stay prices.
- **Pictures:** one of the disk, named relative to the document (PNG, JPEG,
  GIF, WebP, SVG, up to 4 MB), is shown. One of the network is not fetched:
  its place says what it is.
- **Links:** one to a file beside the document opens that file; one to a
  heading (`#its-title`) goes to it; any other is shown in the Output panel
  rather than opened.

## The engines are not in the editor

Mermaid (2.5 MB) and KaTeX (275 KB) are part of neither the editor nor this
extension. The first document that needs one asks whether to download it,
saying from where; then:

- a fixed version is fetched (Mermaid 11.4.1, KaTeX 0.16.11) from
  `cdn.jsdelivr.net`, or from the mirror in `mdpreview.cdn`;
- what comes is checked against the SHA-256 of the published file, written
  in the service. Anything else is neither kept nor run;
- it is kept in the cache folder and checked again each time it is read, so
  it is downloaded once;
- the page runs it inside its frame, which cannot reach the network, the
  window or the disk, with Mermaid's strict level.

Say *Not Now* and the blocks stay as code, with a *Download* button under
them for when you change your mind.

## What the Markdown reader knows

It is the page's own, small on purpose: headings (`#` and underlined),
emphasis, strikethrough, code spans and fenced or indented blocks, lists
(nested, numbered, with `[ ]` tasks), quotes, tables with alignment, links,
pictures, rules, and front matter left out. HTML in the document is shown
as text, never run. Not there: footnotes, reference-style links, syntax
colours in code blocks, and scrolling in step with the editor.

## Settings

| Setting | Default | |
|---|---|---|
| `mdpreview.cdn` | `https://cdn.jsdelivr.net/npm` | Where the engines are downloaded from: an npm mirror. |
| `mdpreview.cache_dir` | (the system's cache folder) | Where they are kept. |

## Building and testing

The service is `server/mdpreview.ray`, a project of its own with the `net`
package (`server/ray.toml`); `make example-extension` builds it. Its tests
are `markdown_preview_…` in `tests/example_services_test.ray` (the service,
its downloads pointed at a server of the test's own) and
`tests/mdpreview_page_browser_test.ray` (the page, with stand-ins for the
engines). No test downloads an engine.
