# GitHub

The open folder's GitHub repository, in ray-sublime: the one its git remote
`origin` names.

- **The GitHub panel** (in the explorer): the open pull requests, the open
  issues, and the current branch's checks. An item clicked opens its sheet.
- **An item's sheet:** an issue or a pull request with its description and
  comments; for a pull request, its branches, its size, whether it can be
  merged, and its checks. Descriptions and comments are shown as text (code
  blocks and inline code kept); nothing in them is loaded or run. *Reload*
  asks again.
- **The status bar:** the current branch's checks (`✓ checks passed`,
  `✗ 2 of 7 checks failed`, `● 3 of 7 checks running`), looked at every
  minute. Clicked, it lists them.
- **Commands:** *GitHub: Open Issue or Pull Request…* (by number),
  *GitHub: Refresh*, *GitHub: Sign In with a Token…*, *GitHub: Sign Out*.
- **For the agent:** `github_list` (the open, closed or all pull requests or
  issues) and `github_item` (one of them whole, with its comments and checks).
  Both only read.

## The token

In this order:

1. The token given with *GitHub: Sign In with a Token…*, kept in the system
   keychain. A classic token needs the `repo` scope for private repositories;
   a fine-grained one, read access to issues, pull requests, checks and
   contents.
2. Otherwise, the GitHub CLI's, when `gh` is installed and signed in
   (`gh auth token`). It is asked for when the service starts and never kept.
3. Otherwise none: a public repository still works, at GitHub's lower rate
   limit (60 requests an hour).

Nothing is ever written to GitHub: every request is a `GET`.

## What it needs

A folder that is a git repository (a worktree too) whose `origin` remote is
on github.com, and the network. GitHub Enterprise servers are not supported
yet.

## Building and testing

The service is `server/github.ray`, a raylang project of its own with the
`net` package (`server/ray.toml`); `make example-extension` builds it. Its
test asks GitHub itself, so it runs only when asked:

```sh
RAY_SUBLIME_TEST_GITHUB=1 make test FILTER=tests/example_services_test.ray
```
