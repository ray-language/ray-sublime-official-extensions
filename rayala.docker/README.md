# Docker

The machine's containers, images, volumes and networks in a column of
their own (the Docker button in the activity bar), and what
you would otherwise type `docker` for.

- **The Docker panel:**
  - *Containers*: the Compose projects first, each with how many of its
    containers run (● all, ◐ some, ○ none), then the containers of no
    project. The running ones are marked ●, the stopped ○, each with its
    image and status.
  - *Images*, with size and age.
  - *Volumes* and *Networks*.
- **What can be done to a row** is on it. The most used are buttons that
  show while the pointer is over the row. All of them are in its
  right-click menu. A click offers them in a list.
  - *A container*:
    - *Open a Shell in It*: bash, or sh where the image has no bash, in a
      terminal of the editor.
    - *Logs*: its last lines (1 000, a setting) in a buffer, both streams,
      without colour codes.
    - *Follow the Logs in the Output Panel*: its lines as it writes them,
      under its name, until the × in the status bar or *Docker: Stop
      Following the Logs*. One container at a time.
    - *Start*, *Stop*, *Restart*.
    - *Details* (ports, id, created) and *Inspect* (`docker inspect`, as
      JSON in a buffer).
    - *Remove…*, for a stopped one.
  - *A Compose project*: start, stop or restart its containers, which
    needs no Compose file; *Down…* removes its containers and networks.
  - *An image*:
    - *Run in a Terminal* (`docker run --rm -it`).
    - *Pull Again*.
    - *Details*, *Inspect*.
    - *Remove…*: an image in use is not removed, and docker's reason is
      shown.
  - *A volume*, *a network*: *Inspect*, *Remove…*. Docker's own networks
    (bridge, host, none) cannot be removed.
  - *Each section*:
    - *Containers*: *Remove Stopped Containers…*.
    - *Images*: *Pull an Image…* and *Remove Dangling Images…*.
    - *Volumes*: *Remove Unused Volumes…*.
    - *Networks*: *Remove Unused Networks…*.
- **Asked a second time:** everything that cannot be undone.
- **From the palette:**
  - *Docker: Containers…*, *Docker: Images…*, *Docker: Volumes…* and
    *Docker: Networks…* ask which one first.
  - *Docker: Pull an Image…*.
  - *Docker: Remove What Is Unused…*.
- **Keeping up:** the lists are asked again after anything is done and,
  once the panel has been drawn, every 15 seconds (a setting); *Docker:
  Refresh* asks now.
- **When docker does not answer** (not installed, the daemon stopped) the
  panel says why, with *Ask again*.

Everything is done by running the `docker` command line; the extension
talks to no socket of its own. The shell and *Run* are typed into a
terminal of the editor (`ray/runInTerminal`), where you see the command
and take it over. An editor too old for that says so, with the command to
run yourself. The buttons and the menu on the rows need a recent editor; an
older one offers the same actions on a click.

Not there yet: starting a Compose project from its file (`up`), building
an image, and removing a running container.

## Settings

| Setting | Default | |
|---|---|---|
| `docker.command` | `docker` | The program asked, and arguments before every other, separated by spaces (`nerdctl`, `docker --context remote`). |
| `docker.refresh_seconds` | `15` | How often the lists are asked again once the panel has been drawn; `0` for never. |
| `docker.log_lines` | `1000` | How many of a container's last lines *Logs* opens. |

## Building and testing

The service is `server/docker.ray`, with nothing but the standard library;
`make example-extension` builds it. Its test is `docker_lists_…` in
`tests/example_services_test.ray`, against `tools/fake_docker.py`: no test
asks or touches the machine's real Docker.
