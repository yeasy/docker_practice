# 附录一：常见问题与错误速查

更多错误排查条目见 [常见错误处理](errors.md)。

## 镜像相关

### 如何批量清理临时镜像文件？

答：可以使用 `docker image prune` 命令，它默认只删除虚悬镜像。加上 `-a` 选项会删除所有未被容器使用的镜像，执行前应先确认。

### 如何查看镜像支持的环境变量？

答：`docker run --rm IMAGE env` 可以列出镜像中已经设置的环境变量。镜像支持但没有默认值的变量不会出现在结果中，需要查阅镜像的说明文档。

### 本地的镜像文件都存放在哪里？

答：在 Linux 上，全新安装的 Docker Engine 29 及以后版本默认使用 containerd 镜像存储。独立运行的 containerd 默认将镜像内容和容器快照保存在 `/var/lib/containerd`，卷和 Docker 配置等数据仍保存在 `/var/lib/docker`。沿用经典 `overlay2` 驱动的安装将镜像层保存在 Docker 数据目录下的 `overlay2/`。具体路径取决于后端和配置，详见 [Docker 数据目录](https://docs.docker.com/engine/daemon/#daemon-data-directory)。

### 构建 Docker 镜像应该遵循哪些原则？

答：每个镜像用途明确，只包含运行所需的内容。要点包括：

* 在满足需求的前提下选择较小的基础镜像，例如 `alpine` 或各语言镜像的 `slim` 版本；
* 用多阶段构建把编译工具留在构建阶段，并在同一条 `RUN` 指令中清理安装包缓存等临时文件；
* 指定基础镜像和主要软件的版本，不安装不需要的依赖；
* 优先安装发行版软件源提供的库，定期重新构建镜像以获得安全更新；
* 只在安装过程中使用的变量写在对应的 `RUN` 指令中，不要用 `ENV` 保留到镜像里；
* 用 `.dockerignore` 文件排除与构建无关的文件。

更多内容请查看 [Dockerfile 最佳实践](../best_practices.md)。

### 碰到网络问题，无法 pull 镜像，命令行指定 http\_proxy 无效？

答：镜像由 Docker 守护进程拉取，在命令行中执行 `export http_proxy=...` 只影响客户端。应在 `daemon.json` 的 `proxies` 字段中[配置守护进程的代理](https://docs.docker.com/engine/daemon/proxy/)，或在 systemd drop-in 文件中设置 `HTTP_PROXY`、`HTTPS_PROXY` 和 `NO_PROXY` 环境变量，然后重启 Docker 服务。

构建过程和容器内应用的代理需要另外设置：可以在 `~/.docker/config.json` 的 `proxies` 字段中统一配置，也可以分别用 `--build-arg` 和 `docker run --env` 指定。

## 容器相关

### 容器退出后，通过 docker container ls 命令查看不到，数据会丢失么？

答：不会。退出的容器处于终止（exited）状态，可以通过 `docker container ls -a` 查看，也可以通过 `docker start` 重新启动。删除容器时，其可写层中的数据会一并删除，命名卷中的数据仍会保留。

### 如何停止所有正在运行的容器？

答：可以使用 `docker stop $(docker container ls -q)` 命令。

### 如何批量清理已经停止的容器？

答：可以使用 `docker container prune` 命令。

### 如何获取某个容器的 PID 信息？

答：可以使用以下命令获取容器主进程在宿主机上的 PID：

```bash
$ docker inspect --format '{{.State.Pid}}' <CONTAINER ID or NAME>
```

### 如何获取某个容器的 IP 地址？

答：可以使用以下命令。容器连接多个网络时，会逐行输出各网络中的地址。

```bash
$ docker inspect --format '{{range .NetworkSettings.Networks}}{{println .IPAddress}}{{end}}' <CONTAINER ID or NAME>
```

旧教程中的 `{{ .NetworkSettings.IPAddress }}` 在 Docker Engine 29 中会报错，因为该字段已经移除。

### 如何给容器指定一个固定 IP 地址，而不是每次重启容器 IP 地址都会变？

答：创建自定义网络并指定子网，然后在启动容器时用 `--ip` 指定地址：

```bash
$ docker network create -d bridge --subnet 172.25.0.0/16 my-net

$ docker run --network=my-net --ip=172.25.3.3 -itd --name=my-container busybox:1.38
```

同一自定义网络中的容器可以直接用容器名互相访问，通常不需要固定 IP。使用 Docker Desktop 时，宿主机无法直接访问 Linux 容器的 IP，应使用端口映射。

### 如何临时退出一个正在交互的容器的终端，而不终止它？

答：对于使用 `-it` 选项启动的容器，依次按 `Ctrl-p` 和 `Ctrl-q`。按 `Ctrl-c` 通常会终止容器内的主进程，容器也随之停止。

### `docker port` 提示 `no public port '80' published for xxx`，该如何处理？

答：`docker port` 只能查看端口映射，不能创建映射。出现这个提示，说明创建容器时没有发布该端口，需要重新创建容器：

* 用 `-p HOST_PORT:CONTAINER_PORT` 指定映射关系，例如 `docker run -d -p 8080:80 nginx:1.30-alpine`；
* 或者用 `-P` 将镜像中 `EXPOSE` 声明的端口全部发布到随机的宿主机端口，再通过 `docker port` 查看实际端口。

`Dockerfile` 中的 `EXPOSE` 只是镜像元数据，不会自动发布端口。

### 可以在一个容器中同时运行多个应用进程么？

答：可以，但一般建议每个容器只运行一个服务，便于单独升级、扩容和查看日志。确实需要在一个容器中运行多个服务时，可以用 `supervisord` 等进程管理工具，具体做法见 [Docker 官方说明](https://docs.docker.com/engine/containers/multi-service_container/)。

### 如何控制容器占用 CPU、内存等系统资源的份额？

答：在 `docker run` 或 `docker create` 命令中使用以下选项：

* `--cpus`：可用 CPU 数量的上限，例如 `--cpus 1.5`；
* `-c, --cpu-shares`：CPU 权重，只在 CPU 资源紧张时影响分配比例；
* `-m, --memory`：内存用量的上限，例如 `-m 512m`；
* `--pids-limit`：进程数的上限。

对于已经创建的容器，可以用 `docker update` 修改这些限制。

## 仓库相关

### Registry、仓库和标签有何关系？

答：Registry（注册服务器）是存储和分发镜像的服务，例如 Docker Hub。一个 Registry 中有多个仓库（Repository），每个仓库存放同一软件的一组镜像，用标签（Tag）区分版本。例如，`docker.io/library/nginx:1.30-alpine` 中，`docker.io` 是 Registry，`library/nginx` 是仓库，`1.30-alpine` 是标签。详见[仓库](../../02_basic_concept/2.3_repository.md)一节。

## 配置相关

### Docker 的配置文件放在哪里，如何修改配置？

答：在 Linux 上，守护进程的配置文件是 `/etc/docker/daemon.json`；rootless 模式下是 `~/.config/docker/daemon.json`。文件不存在时可以自行创建。修改后执行 `sudo systemctl restart docker` 使配置生效，rootless 模式执行 `systemctl --user restart docker`。

使用 Docker Desktop 时，在设置的 Docker Engine 页面中修改。各选项的含义见 [dockerd](../command/dockerd.md)。

### 如何更改 Docker 的默认存储位置？

答：在 Linux 上，运行 `docker info --format '{{.DockerRootDir}}'` 可查看 Docker 的数据目录。可通过 `/etc/docker/daemon.json` 的 `data-root` 指定新位置。使用独立运行的 containerd 存储镜像时，还需单独设置 containerd 的 `root`。修改路径不会搬迁已有数据，修改前应先备份。详见 [Docker 数据目录配置](https://docs.docker.com/engine/daemon/#configure-the-data-directory-location)。

### 使用内存和 swap 限制启动容器时，出现内核不支持的警告，该如何处理？

答：警告内容为 `Your kernel does not support swap limit capabilities or the cgroup is not mounted. Memory limited without swap.`，表示内核没有启用 swap 用量统计，此时只有内存限制生效。Linux 6.1 及以后版本的内核始终启用该统计，不会出现此问题。使用旧内核的 Ubuntu 或 Debian 可以这样开启：

* 编辑 `/etc/default/grub` 文件，设置 `GRUB_CMDLINE_LINUX="cgroup_enable=memory swapaccount=1"`；
* 执行 `sudo update-grub`；
* 重启系统。

根据 [Docker 文档](https://docs.docker.com/engine/daemon/troubleshoot/#kernel-cgroup-swap-limit-capabilities)，启用统计会占用约 1% 的内存，并使系统整体性能下降约 10%。如果不需要限制 swap，可以忽略该警告。

## Docker 与虚拟化

### Docker 与 LXC 有何不同？

答：两者都使用 Linux 的命名空间和 cgroups 实现隔离。Docker 早期通过 LXC 运行容器，后来改用自己的 libcontainer，不再依赖 LXC。两者的主要区别是：

* 用途：LXC 容器通常运行包含 init 的完整系统环境，使用方式接近虚拟机；Docker 容器通常只运行一个应用；
* 镜像：Docker 镜像分层存储，多个镜像可以共用相同的层，并可用 Dockerfile 重复构建；
* 分发：Docker 镜像通过标签和摘要标识版本，可以推送到 Registry，再在其他主机上拉取运行；
* 生态：Docker 镜像遵循 OCI 规范，可以直接用于 Kubernetes、CI 等系统。

### Docker 与 Vagrant 有何不同？

答：Docker 将应用及其依赖打包为镜像，并在容器中运行。Vagrant 用配置文件描述开发机器，可以通过虚拟机提供程序创建整套客户操作系统。

### 开发环境中 Docker 和 Vagrant 该如何选择？

答：若要让团队复用同一套应用服务，可用 Docker Compose 描述服务，并在 macOS 或 Windows 上用 [Docker Desktop](https://docs.docker.com/desktop/) 运行 Linux 容器。若需要测试特定内核、系统启动过程或整台虚拟机的配置，可用 Vagrant 管理相应的虚拟机。

## 其他

### Docker 能在非 Linux 平台上运行么？比如 Windows 或 macOS

答：可以。Docker Desktop 在 Windows 和 macOS 上通过轻量级虚拟机运行 Linux 容器，安装方法见[安装 Docker](../../03_install/README.md)。

### 如何将一台宿主机的 Docker 环境迁移到另一台宿主机？

答：在新主机上用原部署配置重新创建服务，重新拉取镜像，并备份、恢复数据卷和绑定挂载中的应用数据。对运行中的数据库，先制作一致性备份。仅复制 `/var/lib/docker` 会遗漏绑定挂载和独立 containerd 数据目录中的内容。

### 如何进入 Docker 容器的网络命名空间？

答：在运行 Docker Engine 的 Linux 主机上，可以通过容器主进程的 PID 找到其网络命名空间。下例为它注册一个临时名称，查看网络接口后移除名称。先将 `container_id` 设为运行中容器的名称或 ID。

```bash
$ pid=$(docker inspect --format='{{.State.Pid}}' "$container_id")
$ sudo ip netns attach "docker-$pid" "$pid"
$ sudo ip netns exec "docker-$pid" ip address show
$ sudo ip netns delete "docker-$pid"
```

### 如何获取容器绑定到本地哪个 veth 接口上？

答：连接到网桥的容器通过一对 veth 接口与宿主机相连，宿主机一侧的接口名与容器名无关，但可以通过接口索引号找到。容器内的 `/sys/class/net/eth0/iflink` 文件记录了对端接口的索引号：

```bash
$ docker exec <CONTAINER ID or NAME> cat /sys/class/net/eth0/iflink
206
```

然后在运行 Docker Engine 的 Linux 主机上查找该索引号对应的接口：

```bash
$ ip -o link | grep '^206:'
```

两端接口的索引号不一定相邻，不能用容器内接口的索引号加 1 来推算。
