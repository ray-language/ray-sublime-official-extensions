# PostgreSQL & MySQL

Browse and query PostgreSQL and MySQL databases from ray-sublime.

- **Databases: Add Connection…** asks for a URL —
  `postgres://user@host:5432/database` or `mysql://user@host:3306/database`,
  with `?tls=true` for TLS — then the password (unless the URL has it) and a
  name. The connection and its password are kept in the system keychain, not
  in a settings file. **Databases: Remove Connection…** forgets one.
- **The Databases panel** (in the explorer): each connection, its schemas
  (its databases, in MySQL), their tables and views, and each table's columns
  with their types and primary key. A table clicked opens a query sheet on it, with its rows;
  a column clicked shows its type, whether it may be null, its default and its
  position.
- **Databases: New Query…** opens a query sheet on a connection. *Run*
  (mod+Enter) runs the selection, or all of it; the rows come back paged and
  sorted by the server. In PostgreSQL each column's type is in its header's
  tooltip. A statement that takes more than a second shows in the status
  bar, with a × to cancel it.
- **For the agent:** `sql_schema` (the tables and columns of a connection)
  and `sql_query` (the rows of one statement). Both read only, whatever the
  settings say.

## Read-only by default

A query sheet refuses statements that write unless `sql.read_only` is turned
off (Settings > Extensions). Two locks: the statement must start with a word
that only reads (`SELECT`, `WITH`, `SHOW`, `EXPLAIN`, `DESCRIBE`, `TABLE`,
`VALUES`), and it runs inside a read-only transaction, so a write hidden in a
`WITH` is refused by the server. With `sql.read_only` off, a statement that
writes answers with how many rows it changed.

## Settings

| Setting | Default | |
|---|---|---|
| `sql.read_only` | `true` | Whether a query sheet refuses statements that write. |
| `sql.row_limit` | `100` | How many rows a query for the agent gives at most. |

## What it needs

PostgreSQL 10 or later (SCRAM-SHA-256 passwords) and MySQL 5.7 or 8.x
(`caching_sha2_password` or `mysql_native_password`). Each request opens its
own connection and closes it; a server that does not answer is given up on
after 10 s.

## Building and testing

The service is `server/sql.ray`, a raylang project of its own with the `db`
package (`server/ray.toml`). `make example-extension` builds it for this
machine. Its test runs against real servers:

```sh
eval "$(sh tools/sql_test_servers.sh up)"   # PostgreSQL and MySQL in Docker
make test FILTER=tests/example_services_test.ray
sh tools/sql_test_servers.sh down
```
