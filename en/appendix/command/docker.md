## Client Commands — docker

### Client Command Options

* `--config=""` specifies the directory that contains the client configuration files. The default is `~/.docker`.
* `-D, --debug=true|false` enables or disables debug mode. It is disabled by default.
* `-H, --host=[]` specifies the address of the Docker daemon to connect to. It can be a Unix socket (`unix:///path/to/socket`), a TCP address (`tcp://host[:port]`), an SSH address (`ssh://[user@]host[:port]`), or a Windows named pipe (`npipe:////./pipe/docker_engine`). The default on Linux and macOS is `unix:///var/run/docker.sock`.
* `-c, --context=""` specifies the name of the context to use when connecting to the daemon. It takes precedence over the `DOCKER_HOST` environment variable and the default context set by `docker context use`.
* `-l, --log-level="debug|info|warn|error|fatal"` sets the log level. The default is `info`.
* `--tls=true|false` enables or disables TLS for connections to the Docker daemon. It is disabled by default and implied by `--tlsverify`.
* `--tlscacert=~/.docker/ca.pem` specifies the path to the CA certificate file. Only certificates signed by this CA are trusted.
* `--tlscert=~/.docker/cert.pem` specifies the path to the client TLS certificate file.
* `--tlskey=~/.docker/key.pem` specifies the path to the client TLS key file.
* `--tlsverify=true|false` uses TLS and verifies the daemon's certificate. It is disabled by default.
* `-v, --version` prints the client version and exits.

### Client Commands

Run `docker COMMAND --help` for details on how to use each command.

* `attach` connects local standard input, output, and error streams to a running container.
* `bake` builds one or more targets defined in an HCL, JSON, or Compose file. It is equivalent to `docker buildx bake`.
* `build` builds an image from a Dockerfile.
* `builder` manages builds, including clearing the build cache.
* `buildx` extends build capabilities with BuildKit, supporting multiplatform builds, build cache imports and exports, and more (CLI plugin, see Chapter 10).
* `checkpoint` manages container checkpoints to save and restore a container's running state (experimental).
* `commit` creates a new image from changes to a container.
* `compose` defines and runs multicontainer applications (CLI plugin, see Chapter 11).
* `config` manages configurations in a swarm, including creating, inspecting, and removing them.
* `container` manages containers. Commands such as `run`, `ps`, and `exec` are shortcuts for its subcommands.
* `context` manages connection contexts and switches between Docker daemons.
* `cp` copies files between a container and the local host.
* `create` creates a container without starting it.
* `diff` shows changes to a container's filesystem, including added, modified, and deleted files.
* `events` retrieves real-time events from the server.
* `exec` runs a command in a running container.
* `export` exports a container's filesystem as a `tar` archive. Mounted volumes are not included.
* `history` displays an image's history.
* `image` manages images. Commands such as `images`, `pull`, and `build` are shortcuts for its subcommands.
* `images` lists available images.
* `import` creates an image from a `tar` archive, which can be a local file, a URL, or standard input.
* `info` displays system information.
* `init` generates initial project files such as Dockerfile and compose.yaml (CLI plugin).
* `inspect` displays detailed information about containers, images, networks, volumes, and other objects.
* `kill` forcibly stops one or more running containers. It sends `SIGKILL` by default.
* `load` loads images from a tar archive.
* `login` logs in to a registry.
* `logout` logs out of a registry.
* `logs` retrieves a container's logs.
* `manifest` manages image manifests and manifest lists for publishing multiarchitecture images.
* `network` manages Docker networks, including inspecting, creating, and removing networks and connecting and disconnecting containers.
* `node` manages nodes in a swarm, including inspecting, updating, and removing nodes, promoting nodes to managers, and demoting managers.
* `pause` suspends all processes in a container.
* `plugin` manages Docker plugins, including installing, enabling, disabling, and removing them.
* `port` lists a container's port mappings.
* `ps` lists containers. Only running containers are shown by default.
* `pull` downloads an image from a registry.
* `push` uploads an image to a registry.
* `rename` renames a container.
* `restart` restarts one or more containers.
* `rm` removes one or more specified containers.
* `rmi` removes one or more specified images.
* `run` creates a container and runs the specified command in it.
* `save` saves one or more images to a tar archive.
* `scout` analyzes an image's software components and known vulnerabilities (CLI plugin).
* `search` searches Docker Hub for images.
* `secret` manages secrets in a swarm, including creating, inspecting, and removing them.
* `service` manages services in a swarm, including creating, updating, and removing them.
* `stack` manages application stacks in a swarm, including deploying, inspecting, and removing them.
* `start` starts one or more stopped containers.
* `stats` displays resource usage statistics for one or more containers.
* `stop` stops one or more running containers. It sends a stop signal first and kills the container if it does not exit in time.
* `swarm` manages Docker swarms, including creating, joining, leaving, and updating them.
* `system` checks disk usage, removes unused data, and displays system information and events.
* `tag` assigns a tag to an image.
* `top` displays information about processes running in a container.
* `unpause` resumes all suspended processes in a container.
* `update` updates the resource limits and restart policy of one or more containers.
* `version` displays Docker version information.
* `volume` manages Docker volumes, including inspecting, creating, and removing them.
* `wait` blocks until one or more containers stop, then prints their exit codes.

The `config`, `node`, `secret`, `service`, and `stack` commands appear in the `docker --help` list only when the current node is a swarm manager.

### Docker Commands at a Glance

Figure A-1 shows how common commands create and transfer images and change the state of containers.

![build, pull, and load produce images, create and run make containers from them, start, stop, kill, pause, and unpause change container state, and rm removes containers](../_images/cmd_logic.svg)

Figure A-1. How Docker commands relate to images, container states, and registries

The following table groups other common commands by the objects they act on:

| Object | Commands |
|------|------|
| Containers | `ps`, `logs`, `exec`, `attach`, `cp`, `diff`, `inspect`, `port`, `stats`, `top`, `rename`, `update`, `wait` |
| Images | `images`, `history`, `inspect`, `tag`, `rmi` |
| Builds | `buildx`, `bake`, `builder` |
| Networks and volumes | `network`, `volume` |
| Multi-container applications | `compose` |
| Daemon | `info`, `version`, `events`, `system` |
| Swarm clusters | `swarm`, `node`, `service`, `stack`, `secret`, `config` |

### References

* [Official documentation](https://docs.docker.com/reference/cli/docker/)
