# Redis Inspector

Browse a Redis server from the editor: its keys by prefix, a key's value as
a table, and a console for the commands you would type in `redis-cli`.

- **Connections:** *Redis: Add Connection…* asks for a URL,
  `redis://[user:password@]host[:port][/db]` (a password alone is
  `redis://:password@host`; an `@` or a `:` in it is written `%40`, `%3A`),
  and then for a name. They are kept in the keychain, passwords and all,
  never in a file. The connection is tried at once, so a wrong password is
  said then. *Redis: Remove Connection…*, also in the menu of a
  connection's row, forgets one.
- **The Redis panel:** each connection, and under it its keys grouped by
  what stands before each `:` — `user:` with how many keys it holds, then
  `user:42:`, and so on — a level asked for when it is opened. A key shows
  its type.
- **A key clicked** opens a console with the command that reads it whole,
  already run: `GET`, `HGETALL`, `LRANGE … 0 -1`, `SMEMBERS`,
  `ZRANGE … WITHSCORES`, `XRANGE … - +`.
- **The console** (*Console…* under a connection, or *Redis: Open a
  Console…*): write a command, run it (mod+Enter), and its reply is the
  rows under it — field and value for a hash, member and score for a sorted
  set, a property a row for `INFO`, the items for a `SCAN`, a numbered row
  an item for any other list. Sorted by a column clicked, as numbers when
  they are. The first line that is not empty or a `#` comment is the
  command; a word with a space goes in quotes.
- **Read-only at first:** with `redis.read_only` on, the console runs only
  commands that read. Commands that wait or take the connection over
  (`SUBSCRIBE`, `MONITOR`, `BLPOP`, `MULTI`…) are never run.
- **For the agent:** `redis_keys` (the keys that match a pattern) and
  `redis_command` (one reading command, its reply as a table). They only
  read, whatever the setting.

## Limits

- No TLS (`rediss://`), no Cluster or Sentinel, no timeout of its own: a
  server that does not answer is given up on by the editor after 5 s, and
  the question to it stays open until the server closes it.
- Each question opens a connection and closes it.
- A level looks at 20 000 keys at most and shows 500; past that, ask the
  console (`SCAN 0 MATCH user:*`).
- Values are shown as text; one that is not UTF-8 is not shown faithfully.

## Settings

| Setting | Default | |
|---|---|---|
| `redis.read_only` | `true` | The console runs only commands that read. |

## Building and testing

The service is `server/redis.ray`, a project of its own with the `net`
package (`server/ray.toml`); `make example-extension` builds it. Its test is
`redis_inspector_…` in `tests/example_services_test.ray`, against
`tools/fake_redis.py`: no test asks a real server.
