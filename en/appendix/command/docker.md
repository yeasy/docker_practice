## Client Command - docker

### Client Command Options

* `--config=""` specifies the location of the client configuration files. The default is `~/.docker`.
* `-D=true|false` enables or disables debug mode. It is disabled by default.
* `-H, --host=[]` specifies the endpoint on which the Docker daemon listens for commands. It can be a Unix socket (`unix:///path/to/socket`), a file descriptor (`fd://socketfd`), or a TCP socket (`tcp://[host[:port]]`). The default is `unix:///var/run/docker.sock`.
* `-c, --context=""` specifies the name of the context to use when connecting to the daemon. It takes precedence over the `DOCKER_HOST` environment variable and the default context set by `docker context use`.
* `-l, --log-level="debug|info|warn|error|fatal"` sets the log level.
* `--tls=true|false` enables or disables TLS for connections to the Docker daemon. It is disabled by default.
* `--tlscacert=~/.docker/ca.pem` specifies the path to the certificate file used to trust certificates signed by the TLS certificate authority.
* `--tlscert=~/.docker/cert.pem` specifies the path to the trusted TLS certificate file.
* `--tlskey=~/.docker/key.pem` specifies the path to the TLS key file.
* `--tlsverify=true|false` enables TLS verification. It is disabled by default.

### Client Commands

Run `docker COMMAND --help` for details on how to use each command.

* `attach` attaches to a running container.
* `build` builds an image from a Dockerfile.
* `builder` manages builders and the build cache, including inspecting them and clearing the cache.
* `buildx` extends build capabilities with BuildKit, supporting multiplatform builds, build cache imports and exports, and more (CLI plugin, see Chapter 10).
* `checkpoint` manages container checkpoints to save and restore a container's running state (experimental).
* `commit` creates a new image from changes to a container.
* `compose` defines and runs multicontainer applications (CLI plugin, see Chapter 11).
* `config` manages configurations in a swarm, including creating, inspecting, and removing them.
* `container` manages containers. Commands such as `run`, `ps`, and `exec` are shortcuts for its subcommands.
* `context` manages connection contexts and switches between Docker daemons.
* `cp` copies files between a container and the local host.
* `create` creates a container without starting it.
* `diff` shows changes to a container's filesystem, including modified and added files.
* `events` retrieves real-time events from the server.
* `exec` runs a command in a running container.
* `export` exports a container's contents as a `tar` archive.
* `history` displays an image's history.
* `image` manages images. Commands such as `images`, `pull`, and `build` are shortcuts for its subcommands.
* `images` lists available images.
* `import` creates a local image by importing a file (typically a `tar` archive) or directory from a specified path.
* `info` displays system information.
* `init` generates initial project files such as Dockerfile and compose.yaml (CLI plugin).
* `inspect` displays detailed configuration information for a container.
* `kill` shuts down a running container, terminating its processes and releasing all associated resources.
* `load` loads an image from a tar archive.
* `login` registers with or logs in to a Docker registry.
* `logout` logs out of a Docker registry.
* `logs` retrieves a container's logs.
* `manifest` manages image manifests and manifest lists for publishing multiarchitecture images.
* `network` manages Docker networks, including inspecting, creating, and removing networks and connecting and disconnecting containers.
* `node` manages nodes in a swarm, including inspecting, updating, and removing nodes, promoting nodes to managers, and demoting managers.
* `pause` suspends all processes in a container.
* `plugin` manages Docker plugins, including installing, enabling, disabling, and removing them.
* `port` finds the public port mapped to a private port through network address translation (NAT).
* `ps` lists containers on the host.
* `pull` downloads an image or repository from a Docker registry.
* `push` uploads an image or repository to a Docker registry.
* `rename` renames a container.
* `restart` restarts a running container.
* `rm` removes one or more specified containers.
* `rmi` removes one or more specified images.
* `run` creates a container and runs the specified command in it.
* `save` saves an image to a tar archive.
* `scout` analyzes an image's software components and known vulnerabilities (CLI plugin).
* `search` searches Docker Hub for images.
* `secret` manages secrets in a swarm, including creating, inspecting, and removing them.
* `service` manages application services that Docker runs, including creating, updating, and removing them.
* `stack` manages application stacks in a swarm, including deploying, inspecting, and removing them.
* `start` starts a container.
* `stats` displays resource usage statistics for one or more containers.
* `stop` stops a running container.
* `swarm` manages Docker swarms, including creating, joining, leaving, and updating them.
* `system` manages Docker itself, including checking disk usage, removing unused data, and subscribing to events.
* `tag` assigns a tag to an image.
* `top` displays information about processes running in a container.
* `unpause` resumes all suspended processes in a container.
* `update` updates the configuration of one or more specified containers.
* `version` displays Docker version information.
* `volume` manages Docker volumes, including inspecting, creating, and removing them.
* `wait` blocks until a container stops, then prints its exit code.

### Docker Commands at a Glance

Figure A-1 groups common Docker client commands by function.

![Docker command overview](../../_images/cmd_logic.svg)

Figure A-1. Container lifecycle and common Docker commands.

### References

* [Official documentation](https://docs.docker.com/reference/cli/docker/)
