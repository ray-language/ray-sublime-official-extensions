# GitHub

The open folder's GitHub repository, in ray-sublime: the one its git remote
`origin` names. It does the day's small things and takes you to GitHub for
the rest: reviewing, commenting and merging are done better there.

- **The GitHub panel** (its own button in the activity bar):
  - *The repository*: clicked, its page; its menu has *Pull Requests*,
    *Issues*, *Actions* and *Releases*, and *Copy Link*.
  - *The current branch*: its pull request, or *create one on GitHub* (the
    compare page, ready to fill in); and its checks (✓ ✗ ●), each a click
    away from its page.
  - *My Pull Requests*, *Review Requested* and *Issues Assigned to Me* (signed
    in), and the repository's *Open Pull Requests* and *Open Issues*.
  - A pull request or an issue clicked opens it on GitHub. Its buttons:
    *Open on GitHub*, *Copy Link*, and for a pull request *Check It Out*,
    in a terminal of the editor (`gh pr checkout`, or with git alone
    `git fetch origin pull/N/head:pr-N && git switch pr-N`). Its menu also
    has its changes and its checks on GitHub.
- **Commands:**
  - *GitHub: Open Repository on GitHub*.
  - *GitHub: Open This Branch's Pull Request* (or the page to create one) and
    *GitHub: Create a Pull Request on GitHub*.
  - *GitHub: New Issue on GitHub*: GitHub's form, with the file's lines and
    the selection already quoted in it.
  - *GitHub: Open File on GitHub* and *GitHub: Copy Permalink*, also in a
    tab's and a file's menus: the file at the lines selected, pinned to the
    commit GitHub has of the branch, so the link keeps pointing at them.
  - *GitHub: Open Issue or Pull Request…* (by number), *GitHub: Refresh*,
    *GitHub: Sign In with a Token…*, *GitHub: Sign Out*.
- **The status bar:** the current branch's checks (`✓ checks passed`,
  `✗ 2 of 7 checks failed`, `● 3 of 7 checks running`), looked at every
  minute while the window is focused, and as soon as you come back to it.
  Clicked, their page on GitHub.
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
   limit (60 requests an hour), without the groups that are about you.

Nothing is ever written to GitHub: every request is a `GET`.

## The rate limit

GitHub allows a signed-in account 5000 requests an hour, shared with
everything else that uses it (the GitHub CLI, other tools). So the extension
asks for little:

- Every answer is kept with its ETag and asked for again with
  `If-None-Match`; when nothing changed GitHub answers `304 Not Modified`,
  which does not count against the limit.
- The checks are not looked at while the window is in the background.
- Once the limit is spent, nothing is asked until GitHub says it starts
  again, and the panel says when: *GitHub's rate limit is spent until 23:39*.

## Settings

| Setting | Default | |
|---|---|---|
| `github.url` | `https://github.com` | GitHub's address; a GitHub Enterprise server's (`https://github.acme.com`), whose API is under `/api/v3`. |

## What it needs

A folder that is a git repository (a worktree too) whose `origin` remote is
on that GitHub, and the network.

## Building and testing

The service is `server/github.ray`, a raylang project of its own with the
`net` package (`server/ray.toml`); `make example-extension` builds it. Its
test is `github_does_the_days_small_things_…` in
`tests/example_services_test.ray`, against `tools/fake_github.py`, a GitHub
of its own on the machine: no test asks the real one.
