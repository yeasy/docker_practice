# Appendix 1: Frequently Asked Questions and Common Errors

For more troubleshooting guidance, see [Troubleshooting Common Errors](errors.md).

## Images

### How do I remove temporary images in bulk?

Answer: Use `docker image prune`.

### How do I see which environment variables an image supports?

Answer: Use `docker run IMAGE env`.

### Where are local images stored?

Answer: On Linux, fresh installations of Docker Engine 29 and later use the containerd image store by default. A standalone containerd instance stores image content and container snapshots in `/var/lib/containerd` by default. Volumes, Docker configuration, and other data remain in `/var/lib/docker`. Installations that still use the classic `overlay2` driver store image layers in the `overlay2/` subdirectory of the Docker data directory. The exact paths depend on the storage backend and configuration. See [Docker daemon data directory](https://docs.docker.com/engine/daemon/#daemon-data-directory).

### What principles should I follow when building Docker images?

Answer: Give each image a clear purpose and keep its contents to a minimum. Follow these guidelines:

* Choose a small base image that meets your needs. For example, `alpine` is often a good choice and takes up less than 6 MB.
* Remove temporary files, including build artifacts and cached installation packages.
* Specify exact software versions during installation and avoid unnecessary dependencies.
* For security, use system libraries and dependencies whenever possible.
* If an application requires special environment variable settings during installation, restore the previous values afterward for any settings you no longer need.
* When building an image from a Dockerfile, add a .dockerignore file or use a clean working directory.

For more information, see [Dockerfile Best Practices](../best_practices.md).

### Why can’t I pull images even after setting http\_proxy on the command line?

Answer: First, determine which component needs the proxy. For image pulls by the Docker daemon, configure the proxy in the `proxies` field of `daemon.json` or set `HTTP_PROXY` / `HTTPS_PROXY` / `NO_PROXY` in a systemd drop-in. Then restart the Docker service. Configure proxies separately for the Docker CLI, builds, and applications running in containers using `~/.docker/config.json`, `--build-arg`, and `docker run --env`, respectively. Do not put `export http_proxy=...` in `daemon.json`.

## Containers

### After a container exits, it no longer appears in docker container ls. Is its data lost?

Answer: When a container exits, its status changes to `exited`. You can still see it with `docker container ls -a`. Its data remains intact, and you can restart it with `docker start`. Docker clears all data in the container only when you remove it.

### How do I stop all running containers?

Answer: Use `docker stop $(docker container ls -q)`.

### How do I remove stopped containers in bulk?

Answer: Use `docker container prune`.

### How do I find a container’s PID?

Answer: Run the following command:

```bash
docker inspect --format '{{ .State.Pid }}' <CONTAINER ID or NAME>
```

### How do I find a container’s IP address?

Answer: Run the following command:

```bash
docker inspect --format '{{ .NetworkSettings.IPAddress }}' <CONTAINER ID or NAME>
```

### How do I assign a container a fixed IP address so it doesn’t change every time the container restarts?

Answer: Use the following commands to start a container with a fixed IP address:

```bash
$ docker network create -d bridge --subnet 172.25.0.0/16 my-net

$ docker run --network=my-net --ip=172.25.3.3 -itd --name=my-container busybox
```

This fixed IP address is primarily for communication between containers managed by the same Docker daemon. On Docker Desktop, do not rely on the host being able to reach Linux container IP addresses directly. To access container services from the host, use port mappings or mechanisms such as `host.docker.internal`.

### How do I temporarily detach from an interactive container’s terminal without stopping the container?

Answer: Press `Ctrl-p Ctrl-q`. Pressing `Ctrl-c` often terminates the application process inside the container, which in turn stops the container.

### Why does `docker port` report “Error：No public port ‘80’ published for xxx” when I try to map a container port?

Answer:

* When creating the container, explicitly publish the port with `-p HOST_PORT:CONTAINER_PORT` or `--publish`. For example, run `docker run -p 8080:80 nginx`.
* To publish all ports declared by `EXPOSE` in the image to randomly assigned host ports, use `-P` / `--publish-all`. Then run `docker ps` to see the assigned ports.
* `EXPOSE` in a `Dockerfile` only adds image metadata. It does not automatically publish ports.

### Can I run multiple application processes in a single container?

Answer: Running multiple application processes in the same container is generally discouraged. If you need to do so, you can use a process manager such as `supervisord` to manage them. See the [official Docker documentation](https://docs.docker.com/engine/containers/multi-service_container/).

### How do I control a container’s share of system resources such as CPU and memory?

Answer: When you create a container with `docker create` or create and start one with `docker run`, use -c|--cpu-shares\[=0] to set its relative CPU weight and -m|--memory\[=MEMORY] to set its memory limit.

## Repositories

### How do repositories, registries, and registry indexes relate to one another?

A repository holds a collection of related images, such as images for different versions of the same application.

A registry stores the image files themselves. A registry index manages user accounts, permissions, searches, tags, and related information. The registry relies on the index for administrative functions such as authentication.

## Configuration

### Where is the Docker configuration file, and how do I change the configuration?

Answer: On systems that use `systemd`, such as Ubuntu 22.04+, Debian 12+, and Rocky/Alma/CentOS Stream 9+, edit `/etc/docker/daemon.json`.

### How do I change Docker’s default storage location?

Answer: On Linux, run `docker info --format '{{.DockerRootDir}}'` to see Docker’s data directory. Set `data-root` in `/etc/docker/daemon.json` to specify a new location. If you use a standalone containerd image store, you must also configure containerd’s `root` separately. Back up the original data before configuring the new path. Changing the path alone does not move existing data. See [Configure the Docker data directory location](https://docs.docker.com/engine/daemon/#configure-the-data-directory-location).

### Why do I get a kernel support warning when starting a container with memory and swap limits?

Answer: Warnings such as `WARNING: Your kernel does not support cgroup swap limit` appear because the system disables memory and swap accounting by default. Enabling accounting incurs a performance penalty. To enable it, follow these steps:

* Edit `/etc/default/grub` (on Ubuntu, for example) and set `GRUB_CMDLINE_LINUX="cgroup_enable=memory swapaccount=1"`.
* Update GRUB with `$ sudo update-grub`.
* Restart the system.

## Docker and Virtualization

### How does Docker differ from LXC?

Answer: LXC uses Linux technologies to implement containers. Docker improves on this approach in several areas:

* Portability: Docker abstracts container configuration so you can move containers from one platform to another.
* Image system: The OverlayFS-based image system simplifies container distribution and uses storage efficiently by keeping only one copy of each shared image layer.
* Version management: Docker uses a versioning model similar to Git’s, making images easier to create and manage.
* Repository system: Repositories significantly reduce the cost of distributing and managing images.
* Ecosystem: Support for Docker in existing tools and platforms, such as configuration management tools and cloud platforms, along with Docker-based PaaS and CI systems, makes Docker easier to use in a wider range of applications.

### How does Docker differ from Vagrant?

Answer: Docker packages applications and their dependencies into images and runs them in containers. Vagrant uses configuration files to describe development machines and can provision a complete guest operating system through a virtual machine provider.

### Should I use Docker or Vagrant for development?

Answer: If your team needs to reuse the same set of application services, define them with Docker Compose and use [Docker Desktop](https://docs.docker.com/desktop/) to run Linux containers on macOS or Windows. If you need to test a specific kernel, the system boot process, or the configuration of an entire virtual machine, use Vagrant to manage the virtual machines you need.

## Other Questions

### Can Docker run on platforms other than Linux, such as Windows or macOS?

Answer: Yes. For installation instructions, see [Installing Docker](../../03_install/README.md).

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

Answer: When a Docker container starts, it connects to the local bridge through a pair of veth interfaces. The interface names bear no relation to the container name, making it difficult to identify the corresponding pair.

One of the simplest methods is to check the interface indexes. Run `ip a` inside the container and note the index at the beginning of the local interface entry, such as `205`. Add 1 to get `206`. Then run `ip a` on the host and find the interface with index `206`. These two interfaces form the connected veth pair.
