# Task Runner

The open folder's tasks, in a panel of the explorer.

- **Where tasks come from:**
  - the `Makefile`'s targets (`GNUmakefile`, `makefile`, `Makefile`), each
    with what a `## target: text` comment says about it; pattern rules,
    `.PHONY` and variable assignments are not targets;
  - `package.json`'s scripts, run with the package manager whose lock file
    is there (`pnpm`, `yarn`, `bun`; otherwise `npm`);
  - where there is a `ray.toml`: `ray check`, `ray run`, `ray build`.
- **Running one:** click it in the panel, or *Tasks: Run Task…* to choose
  from all of them. It runs in the open folder, one at a time, without a
  shell. Its lines go to the Output panel as they come (colour codes taken
  out).
- **While it runs:** a progress item in the status bar, whose × stops it
  (or *Tasks: Stop the Running Task*; the panel has a *■ Stop* entry too).
- **When it ends:** the status bar says how (`✓`, `✗`, `■`) and each task in
  the panel keeps its last outcome (`✓ 12 s`, `✗ exit 2`, `■ stopped`).
  Clicking the status bar item, or *Tasks: Show Last Output*, opens all it
  wrote in a buffer. *Tasks: Run Last Task Again* does that.

A `Makefile` or a `package.json` saved is read again.

## What it needs

The programs the tasks name (`make`, `npm`…) on your `PATH`.

## Building and testing

The service is `server/tasks.ray`, with nothing but the standard library;
`make example-extension` builds it. Its test is `task_runner_…` in
`tests/example_services_test.ray`.
