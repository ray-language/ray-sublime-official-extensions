# CSV Viewer

A CSV or TSV file as a table, beside its text.

- **CSV: Open as Table** — in the menu of a `.csv`, `.tsv`, `.tab` or `.psv`
  file's tab, of the file in the side bar, or of its editor, and in the
  palette with the file in front. The table opens in a tab of its own; the
  file stays open as text, and goes on opening as text.
- **The table:** the first row names the columns. Click a header to sort by
  it — as numbers when every value of the column is one — and again for the
  other way. Rows come a page at a time; a row double-clicked is shown whole.
- **The filter** is what you write over the table, a condition a line, all of
  them to hold; *Run* (mod+Enter) applies it:

  ```
  city = Lima          a column compared: = != > >= < <=
  total >= 100         (as numbers when both sides are numbers)
  name ~ ana           ~ is "contains"
  garcía               anything else: text found in any column
  # a comment
  ```

  Text is compared without regard to case. A column name with spaces can go
  in quotes.
- **What it reads:** commas, semicolons, tabs or `|` (found from the first
  line; `.tsv` and `.tab` are tabs, `.psv` is `|`), cells in quotes holding
  the separator, line breaks and `""`. A header that repeats is told apart
  (`name`, `name 2`); short rows are filled out. Files up to 64 MB, in UTF-8.
- **Keeping up:** the file is read once and kept; when it changes on disk,
  the next page, sort or filter reads it again.

It only reads: to change the data, edit the text.

## Building and testing

The service is `server/csv.ray`, with nothing but the standard library;
`make example-extension` builds it. Its test is `csv_viewer_…` in
`tests/example_services_test.ray`. It needs ray-sublime's `ray/openSheet`
with `run` (after 0.1.26) to show the rows as it opens; on 0.1.26 the table
waits for *Run*.
