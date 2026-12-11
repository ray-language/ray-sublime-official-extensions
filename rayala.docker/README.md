# Docker

The machine's containers and images in a panel of the explorer, and what
you would otherwise type `docker` for.

- **The Docker panel:** *Containers* — the running ones first (●), then the
  stopped (○), each with its image, its status and its Compose project —
  and *Images*, with size and age.
- **A container clicked** offers what can be done with it:
  - *Start*, *Stop*, *Restart*;
  - *Logs*: its last lines (1 000, a setting) in a buffer, both streams,
    without colour codes;
  - *Follow the Logs in the Output Panel*: its lines as it writes them,
    under its name, until the × in the status bar or *Docker: Stop
    Following the Logs*. One container at a time;
  - *Details* (ports, id, created) and *Inspect* (`docker inspect`, as JSON
    in a buffer);
  - *Remove…*, for a stopped one, asked a second time.
- **An image clicked:** *Details*, *Inspect*, *Remove…* (asked a second
  time; an image in use is not removed, and docker's reason is shown).
- **From the palette:** *Docker: Containers…* and *Docker: Images…* ask
  which one first.
- **Keeping up:** the lists are asked again after anything is done and,
  once the panel has been drawn, every 15 seconds (a setting); *Docker:
  Refresh* asks now.
- **When docker does not answer** (not installed, the daemon stopped) the
  panel says why, with *Ask again*.

Everything is done by running the `docker` command line; the extension
talks to no socket of its own. Not there yet: volumes and networks, Compose
projects as a group to start and stop, a shell in a container, pulling and
building, and removing a running container.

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
