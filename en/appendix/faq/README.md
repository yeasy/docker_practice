# Appendix I. Frequently Asked Questions and Common Errors

For more troubleshooting guidance, see [Troubleshooting Common Errors](errors.md).

## Images

### How do I remove temporary images in bulk?

Answer: Use `docker image prune`, which removes only dangling images by default. The `-a` option removes all images not used by a container, so check what you still need first.

### How do I see which environment variables an image supports?

Answer: `docker run --rm IMAGE env` lists the environment variables already set in the image. It does not show supported variables that have no default value. For those, check the image’s documentation.

### Where are local images stored?

Answer: On Linux, fresh installations of Docker Engine 29 and later use the containerd image store by default. A standalone containerd instance stores image content and container snapshots in `/var/lib/containerd` by default. Volumes, Docker configuration, and other data remain in `/var/lib/docker`. Installations that still use the classic `overlay2` driver store image layers in the `overlay2/` subdirectory of the Docker data directory. The exact paths depend on the storage backend and configuration. See [Docker daemon data directory](https://docs.docker.com/engine/daemon/#daemon-data-directory).

### What principles should I follow when building Docker images?

Answer: Give each image a clear purpose and keep its contents to a minimum. Follow these guidelines:

* Choose a small base image that meets your needs, such as `alpine` or the `slim` variant of a language image.
* Use multi-stage builds to keep build tools in the build stage, and remove temporary files such as package caches in the same `RUN` instruction that creates them.
* Specify versions for the base image and major software, and do not install unnecessary dependencies.
* Prefer libraries from the distribution’s package repositories, and rebuild images regularly to pick up security updates.
* Set variables needed only during installation in the corresponding `RUN` instruction. Do not use `ENV`, which keeps them in the image.
* Use a `.dockerignore` file to exclude files that the build does not need.

For more information, see [Dockerfile Best Practices](../best_practices.md).

### Why can’t I pull images even after setting http\_proxy on the command line?

Answer: The Docker daemon pulls images, but running `export http_proxy=...` on the command line affects only the client. [Configure a proxy for the daemon](https://docs.docker.com/engine/daemon/proxy/) in the `proxies` field of `daemon.json`, or set the `HTTP_PROXY`, `HTTPS_PROXY`, and `NO_PROXY` environment variables in a systemd drop-in file. Then restart the Docker service.

Builds and applications running in containers need separate proxy settings. You can configure both in the `proxies` field of `~/.docker/config.json`, or use `--build-arg` for builds and `docker run --env` for containers.

## Containers

### After a container exits, it no longer appears in docker container ls. Is its data lost?

Answer: No. A stopped container has the status `exited`. You can see it with `docker container ls -a` and restart it with `docker start`. Removing the container also deletes the data in its writable layer. Data in named volumes is kept.

### How do I stop all running containers?

Answer: Use `docker stop $(docker container ls -q)`.

### How do I remove stopped containers in bulk?

Answer: Use `docker container prune`.

### How do I find a container’s PID?

Answer: Use the following command to get the PID of the container’s main process on the host:

```bash
$ docker inspect --format '{{.State.Pid}}' <CONTAINER ID or NAME>
```

### How do I find a container’s IP address?

Answer: Use the following command. If the container is connected to several networks, the command prints its address in each network on a separate line.

```bash
$ docker inspect --format '{{range .NetworkSettings.Networks}}{{println .IPAddress}}{{end}}' <CONTAINER ID or NAME>
```

The `{{ .NetworkSettings.IPAddress }}` template in older tutorials fails in Docker Engine 29 because the field has been removed.

### How do I assign a container a fixed IP address so it doesn’t change every time the container restarts?

Answer: Create a user-defined network with a subnet, then use `--ip` to specify the address when you start the container:

```bash
$ docker network create -d bridge --subnet 172.25.0.0/16 my-net

$ docker run --network=my-net --ip=172.25.3.3 -itd --name=my-container busybox:1.38
```

Containers on the same user-defined network can reach each other by container name, so you usually do not need fixed IP addresses. On Docker Desktop, the host cannot reach the IP addresses of Linux containers directly. Use port mappings instead.

### How do I temporarily detach from an interactive container’s terminal without stopping the container?

Answer: If you started the container with `-it`, press `Ctrl-p` and then `Ctrl-q`. Pressing `Ctrl-c` usually terminates the main process in the container, which stops the container.

### What should I do when `docker port` reports `no public port '80' published for xxx`?

Answer: `docker port` only displays port mappings. It cannot create them. The message means that the port was not published when the container was created, so you need to create the container again:

* Use `-p HOST_PORT:CONTAINER_PORT` to specify the mapping. For example, run `docker run -d -p 8080:80 nginx:1.30-alpine`.
* Alternatively, use `-P` to publish all ports declared by `EXPOSE` in the image to random host ports, then run `docker port` to see the assigned ports.

`EXPOSE` in a `Dockerfile` only adds image metadata. It does not publish ports.

### Can I run multiple application processes in a single container?

Answer: Yes, but it is usually better to run one service per container so that you can upgrade, scale, and view logs for each service separately. If you do need several services in one container, you can use a process manager such as `supervisord`. See the [official Docker documentation](https://docs.docker.com/engine/containers/multi-service_container/).

### How do I control a container’s share of system resources such as CPU and memory?

Answer: Use the following options with `docker run` or `docker create`:

* `--cpus` limits the number of CPUs the container can use, as in `--cpus 1.5`.
* `-c, --cpu-shares` sets a CPU weight that affects allocation only when CPU time is scarce.
* `-m, --memory` limits memory usage, as in `-m 512m`.
* `--pids-limit` limits the number of processes.

To change these limits for an existing container, use `docker update`.

## Repositories

### How do registries, repositories, and tags relate to one another?

Answer: A registry is a service that stores and distributes images, such as Docker Hub. It contains multiple repositories. Each repository holds a set of images for the same software and uses tags to distinguish the versions. In `docker.io/library/nginx:1.30-alpine`, for example, `docker.io` is the registry, `library/nginx` is the repository, and `1.30-alpine` is the tag. For details, see [Repositories](../../02_basic_concept/2.3_repository.md).

## Configuration

### Where is the Docker configuration file, and how do I change the configuration?

Answer: On Linux, the daemon configuration file is `/etc/docker/daemon.json`. In rootless mode, it is `~/.config/docker/daemon.json`. Create the file if it does not exist. After you change it, run `sudo systemctl restart docker` to apply the configuration, or `systemctl --user restart docker` in rootless mode.

On Docker Desktop, edit the configuration on the Docker Engine page in Settings. For descriptions of the options, see [dockerd](../command/dockerd.md).

### How do I change Docker’s default storage location?

Answer: On Linux, run `docker info --format '{{.DockerRootDir}}'` to see Docker’s data directory. Set `data-root` in `/etc/docker/daemon.json` to specify a new location. If a standalone containerd instance stores your images, you must also set containerd’s `root`. Changing the path does not move existing data, so back up the data first. See [Configure the Docker data directory location](https://docs.docker.com/engine/daemon/#configure-the-data-directory-location).

### Why do I get a kernel support warning when starting a container with memory and swap limits?

Answer: The warning reads `Your kernel does not support swap limit capabilities or the cgroup is not mounted. Memory limited without swap.` It means that swap accounting is not enabled in the kernel, so only the memory limit takes effect. Linux 6.1 and later always enable swap accounting and do not have this problem. On Ubuntu or Debian with an older kernel, enable it as follows:

* Edit `/etc/default/grub` and set `GRUB_CMDLINE_LINUX="cgroup_enable=memory swapaccount=1"`.
* Run `sudo update-grub`.
* Restart the system.

According to the [Docker documentation](https://docs.docker.com/engine/daemon/troubleshoot/#kernel-cgroup-swap-limit-capabilities), accounting uses about 1% of memory and reduces overall performance by about 10%. You can ignore the warning if you do not need to limit swap.

## Docker and Virtualization

### How does Docker differ from LXC?

Answer: Both use Linux namespaces and cgroups for isolation. Docker originally ran containers through LXC, then switched to its own libcontainer and no longer depends on LXC. The main differences are:

* Purpose: An LXC container usually runs a complete system environment that includes init, and you use it much like a virtual machine. A Docker container usually runs a single application.
* Images: Docker images are stored in layers that multiple images can share, and a Dockerfile makes builds repeatable.
* Distribution: Tags and digests identify Docker image versions. You can push an image to a registry and pull it on another host.
* Ecosystem: Docker images follow the OCI specification and work directly with Kubernetes, CI, and other systems.

### How does Docker differ from Vagrant?

Answer: Docker packages applications and their dependencies into images and runs them in containers. Vagrant uses configuration files to describe development machines and can provision a complete guest operating system through a virtual machine provider.

### Should I use Docker or Vagrant for development?

Answer: If your team needs to reuse the same set of application services, define them with Docker Compose and use [Docker Desktop](https://docs.docker.com/desktop/) to run Linux containers on macOS or Windows. If you need to test a specific kernel, the system boot process, or the configuration of an entire virtual machine, use Vagrant to manage the virtual machines you need.

## Other Questions

### Can Docker run on platforms other than Linux, such as Windows or macOS?

Answer: Yes. Docker Desktop runs Linux containers in a lightweight virtual machine on Windows and macOS. For installation instructions, see [Installing Docker](../../03_install/README.md).

### How do I migrate a Docker environment from one host to another?

Answer: Recreate the services on the new host using the original deployment configuration, pull the images again, and back up and restore application data in volumes and bind mounts. For running databases, create a consistent backup first. Copying only `/var/lib/docker` leaves out data in bind mounts and in a separate containerd data directory.

### How do I enter a Docker container’s network namespace?

Answer: On a Linux host running Docker Engine, you can locate a container’s network namespace using the PID of its main process. The following example assigns the namespace a temporary name, lists its network interfaces, and then removes the name. First, set `container_id` to the name or ID of a running container.

```bash
$ pid=$(docker inspect --format='{{.State.Pid}}' "$container_id")
$ sudo ip netns attach "docker-$pid" "$pid"
$ sudo ip netns exec "docker-$pid" ip address show
$ sudo ip netns delete "docker-$pid"
```

### How do I find the host-side veth interface connected to a container?

Answer: A container on a bridge network is connected to the host through a pair of veth interfaces. The name of the host-side interface has no relation to the container name, but you can find the interface by its index. Inside the container, `/sys/class/net/eth0/iflink` contains the index of the peer interface:

```bash
$ docker exec <CONTAINER ID or NAME> cat /sys/class/net/eth0/iflink
206
```

Then find the interface with that index on the Linux host running Docker Engine:

```bash
$ ip -o link | grep '^206:'
```

The two indexes are not necessarily consecutive, so you cannot find the peer by adding 1 to the index of the interface in the container.
