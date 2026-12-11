# HTTP Client

Write HTTP requests in a `.http` or `.rest` file and send them from the
editor.

```http
@host = https://api.example.com

### list users
GET {{host}}/users?page=2
Authorization: Bearer {{$secret token}}
Accept: application/json

### add one
POST {{host}}/users
Content-Type: application/json

{"name": "Ada"}
```

- **HTTP: Send Request at the Caret** (the editor's menu on these files, or
  the palette) sends the request the caret is in. What is sent is the text
  as you see it, saved or not.
- **A request** starts after a `###` line: `METHOD URL` (a URL alone is a
  `GET`), then headers, then, after a blank line, the body. `#` and `//`
  start a comment.
- **Variables:** `@name = value` anywhere in the file, used as `{{name}}`;
  a value can use other variables.
- **Secrets:** `{{$secret name}}` is asked for, hidden, the first time a
  request uses it, and kept in the system keychain; it never goes in the
  file. *HTTP: Forget a Secret…* takes one away, so it is asked for again.
- **The response:** its status, time, size and headers go to the Output
  panel; its body opens in a buffer, JSON laid out a key a line, with the
  syntax its content type says. A body that is not text is not opened: its
  size and type are said.
- **While it is on its way:** past a second, a progress item in the status
  bar, whose × gives it up. Requests have `http.timeout_seconds` (30).

A JSON body sent without a `Content-Type` gets `application/json`.

## Settings

| Setting | Default | |
|---|---|---|
| `http.timeout_seconds` | `30` | How long a request may take. |
| `http.show_headers` | `true` | Whether the response's headers go to the Output panel. |

## Building and testing

The service is `server/http.ray`, a raylang project with the `net` package
(`server/ray.toml`); `make example-extension` builds it. Its test
(`http_client_…` in `tests/example_services_test.ray`) runs against
`tools/fake_http.py`, a server of the test's own.
