## 附录七：术语表

本附录解释书中常见的术语。

## A

* **Alpine**：一个轻量级的 Linux 发行版，常作为基础镜像用于构建体积较小的 Docker 镜像。
* **API (Application Programming Interface)**：应用程序编程接口。Docker 守护进程提供 RESTful API，供客户端和其他程序调用。

## B

* **Base Image（基础镜像）**：Dockerfile 中 `FROM` 指令引用的镜像，新镜像在它之上构建。常用的有操作系统镜像（如 `ubuntu`、`alpine`）和语言运行时镜像（如 `python`、`node`）。
* **BuildKit**：Docker 的镜像构建引擎，支持并行构建、缓存导入导出和构建时挂载。自 Docker 23.0 起，它是构建 Linux 镜像的默认引擎。
* **Buildx**：Docker CLI 的构建插件，通过 BuildKit 提供多平台镜像构建等功能。

## C

* **Cgroups (Control Groups)**：控制组，Linux 内核特性，用于限制和统计一组进程使用的资源（如 CPU、内存、磁盘 I/O 和进程数）。
* **Cluster（集群）**：一组协同工作的节点（如主机、虚拟机等），在容器领域常指 Kubernetes 集群。
* **Compose (Docker Compose)**：用于定义和运行多容器应用的工具，在 YAML 文件中描述应用的服务、网络和数据卷。
* **Container（容器）**：镜像的运行实例，在镜像的只读层之上增加一个可写层，并与其他容器和宿主机隔离。
* **containerd**：CNCF 毕业的容器运行时，负责镜像的传输与存储，并管理容器的生命周期。Docker 和 Kubernetes 都可以使用它。

## D

* **Daemon（守护进程）**：Docker 的后台进程 `dockerd`，负责处理 Docker API 请求，管理镜像、容器、网络和数据卷等对象。
* **Docker**：开源的容器平台，将应用及其依赖打包为镜像，并以容器的形式运行。
* **Docker Desktop**：集成了 Docker Engine、Docker CLI、Docker Compose 和 Kubernetes 等组件的桌面应用，适用于 macOS、Windows 和 Linux。
* **Docker Hub**：Docker 公司运营的公共 Registry，也是 Docker 默认使用的 Registry。
* **Dockerfile**：描述镜像构建步骤的文本文件，Docker 按照其中的指令构建镜像。

## E

* **etcd**：强一致的分布式键值存储，Kubernetes 用它保存集群状态。

## I

* **Image（镜像）**：用于创建容器的只读模板，包含应用所需的文件系统和运行配置。

## K

* **Kubernetes (K8s)**：开源的容器编排引擎，用于自动化容器化应用程序的部署、扩展和管理。

## L

* **Layer（镜像层）**：镜像由多个只读层组成，Dockerfile 中的 `RUN`、`COPY` 和 `ADD` 指令会产生新的文件系统层。各层通过联合文件系统叠加，形成完整的文件系统。

## M

* **Multistage Build（多阶段构建）**：在一个 Dockerfile 中使用多个 `FROM` 指令，只把所需的构建产物从前面的阶段复制到最终阶段，以减小镜像体积。

## N

* **Namespace（命名空间）**：Linux 内核特性，用于隔离进程、网络、挂载点等系统资源，使容器内的进程只能看到自己的一份。
* **Node（节点）**：容器集群（如 Kubernetes）中的一台工作机器，可以是物理机或虚拟机。

## O

* **OCI (Open Container Initiative)**：开放容器倡议，Linux 基金会下的项目，制定容器运行时、镜像格式和镜像分发三项规范。
* **Orchestration（编排）**：自动完成容器的部署、调度、扩缩容和网络配置，常用工具有 Kubernetes 和 Docker Swarm。

## P

* **Pod**：Kubernetes 中可部署的最小计算单元，包含一个或多个紧密相关的容器，这些容器共享网络命名空间，并可以共享存储卷。
* **Prometheus**：开源的监控和告警系统，CNCF 毕业项目，常用于监控容器和 Kubernetes 集群。

## R

* **Registry（注册服务器）**：存储和分发镜像的服务，例如 Docker Hub。
* **Repository（仓库）**：同一软件的镜像集合，用标签区分版本，例如 `nginx`。一个 Registry 中可以有多个 Repository。

## S

* **Swarm (Docker Swarm)**：Docker Engine 内置的集群管理和编排功能，将多台 Docker 主机组成一个集群。维护节点时通常将节点可用性设为 `Drain`，这只影响 Swarm 服务的调度，不会停止该节点上独立运行的容器。

## U

* **UFS (Union File System)**：联合文件系统，将多个目录叠加为一个统一的视图，写入的内容只保存在最上层。Docker 在 Linux 上通常使用 OverlayFS。

## V

* **Volume（数据卷）**：由 Docker 管理的存储，挂载到容器内的目录，不经过联合文件系统。用于持久保存数据，或在多个容器之间共享文件。
