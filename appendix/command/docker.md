## 客户端命令 - docker

### 客户端命令选项

* `--config=""`：指定客户端配置文件所在的目录，默认为 `~/.docker`；
* `-D, --debug=true|false`：是否启用调试模式，默认不启用；
* `-H, --host=[]`：指定要连接的 Docker 守护进程地址，可以为 Unix 套接字 `unix:///path/to/socket`、TCP 地址 `tcp://host[:port]`、SSH 地址 `ssh://[user@]host[:port]` 或 Windows 命名管道 `npipe:////./pipe/docker_engine`，在 Linux 和 macOS 上默认为 `unix:///var/run/docker.sock`；
* `-c, --context=""`：指定连接守护进程时使用的上下文名称，优先于 `DOCKER_HOST` 环境变量和 `docker context use` 设定的默认上下文；
* `-l, --log-level="debug|info|warn|error|fatal"`：指定日志输出级别，默认为 `info`；
* `--tls=true|false`：是否使用 TLS 连接 Docker 守护进程，默认为否，启用 `--tlsverify` 时自动开启；
* `--tlscacert=~/.docker/ca.pem`：CA 证书文件路径，只信任由该 CA 签发的证书；
* `--tlscert=~/.docker/cert.pem`：客户端 TLS 证书文件路径；
* `--tlskey=~/.docker/key.pem`：客户端 TLS 密钥文件路径；
* `--tlsverify=true|false`：是否使用 TLS 并校验守护进程的证书，默认为否；
* `-v, --version`：输出客户端版本后退出。

### 客户端命令

可以通过 `docker COMMAND --help` 来查看这些命令的具体用法。

* `attach`：将本地的标准输入、输出和错误流连接到一个正在运行的容器；
* `bake`：按照 HCL、JSON 或 Compose 文件的定义，一次构建一个或多个目标，等同于 `docker buildx bake`；
* `build`：从一个 Dockerfile 创建一个镜像；
* `builder`：管理构建，包括清理构建缓存等；
* `buildx`：扩展构建能力（BuildKit），支持多平台构建、构建缓存导入导出等（CLI 插件，详见第 10 章）；
* `checkpoint`：管理容器检查点，用于保存和恢复容器运行状态（实验特性）；
* `commit`：从一个容器的修改中创建一个新的镜像；
* `compose`：定义并运行多容器应用（CLI 插件，详见第 11 章）；
* `config`：管理 swarm 集群中的配置项，包括创建、查看、删除等；
* `container`：管理容器，`run`、`ps`、`exec` 等均是其子命令的快捷形式；
* `context`：管理连接上下文，在多个 Docker 守护进程之间切换；
* `cp`：在容器和本地宿主系统之间复制文件；
* `create`：创建一个新容器，但并不运行它；
* `diff`：查看容器文件系统的变化，包括增加、修改和删除的文件；
* `events`：从服务端获取实时的事件；
* `exec`：在运行的容器内执行命令；
* `export`：将容器的文件系统导出为一个 `tar` 包，不包含挂载的数据卷；
* `history`：显示一个镜像的历史信息；
* `image`：管理镜像，`images`、`pull`、`build` 等均是其子命令的快捷形式；
* `images`：列出存在的镜像；
* `import`：导入一个 `tar` 包来创建镜像，来源可以是本地文件、URL 或标准输入；
* `info`：显示一些相关的系统信息；
* `init`：为项目生成 Dockerfile、compose.yaml 等初始文件（CLI 插件）；
* `inspect`：显示容器、镜像、网络、数据卷等对象的详细信息；
* `kill`：强制终止一个或多个运行中的容器，默认发送 `SIGKILL` 信号；
* `load`：从一个 tar 包中加载镜像；
* `login`：登录到一个 Registry；
* `logout`：从一个 Registry 登出；
* `logs`：获取容器的日志；
* `manifest`：管理镜像的 manifest 与 manifest list，用于发布多架构镜像；
* `network`：管理 Docker 的网络，包括查看、创建、删除，以及连接、断开容器等；
* `node`：管理 swarm 集群中的节点，包括查看、更新、删除节点，以及将节点提升为管理节点或降级等；
* `pause`：暂停一个容器中的所有进程；
* `plugin`：管理 Docker 插件，包括安装、启用、禁用、删除等；
* `port`：查看容器的端口映射；
* `ps`：列出容器，默认只列出运行中的容器；
* `pull`：从 Registry 拉取镜像；
* `push`：将镜像推送到 Registry；
* `rename`：重命名一个容器；
* `restart`：重启一个或多个容器；
* `rm`：删除给定的若干个容器；
* `rmi`：删除给定的若干个镜像；
* `run`：创建一个新容器，并在其中运行给定命令；
* `save`：将一个或多个镜像保存为 tar 包；
* `scout`：分析镜像的软件成分与已知漏洞（CLI 插件）；
* `search`：在 Docker Hub 中搜索镜像；
* `secret`：管理 swarm 集群中的密钥，包括创建、查看、删除等；
* `service`：管理 swarm 集群中的服务，包括创建、更新、删除等；
* `stack`：管理 swarm 集群中的应用栈，包括部署、查看、删除等；
* `start`：启动一个或多个已停止的容器；
* `stats`：输出（一个或多个）容器的资源使用统计信息；
* `stop`：停止一个或多个运行中的容器，先发送停止信号，超时后强制终止；
* `swarm`：管理 Docker swarm 集群，包括创建、加入、退出、更新等；
* `system`：查看磁盘占用、清理无用数据、获取系统信息和事件等；
* `tag`：为一个镜像打标签；
* `top`：查看一个容器中正在运行的进程；
* `unpause`：将一个容器内所有的进程从暂停状态中恢复；
* `update`：更新一个或多个容器的资源限制和重启策略；
* `version`：输出 Docker 的版本信息；
* `volume`：管理数据卷，包括查看、创建、删除等；
* `wait`：阻塞直到一个或多个容器停止，然后输出它们的退出码。

`config`、`node`、`secret`、`service` 和 `stack` 只在当前节点是 swarm 集群的管理节点时，才会出现在 `docker --help` 的命令列表中。

### 一张图总结 Docker 的命令

图 A-1 展示常用命令如何生成和传送镜像、改变容器状态。

![build、pull、load 得到镜像，create 和 run 由镜像创建容器，start、stop、kill、pause、unpause 改变容器状态，rm 删除容器](../_images/cmd_logic.svg)

图 A-1：Docker 命令与镜像、容器状态和 Registry 的关系

图中没有列出的常用命令，按操作对象归类如下：

| 操作对象 | 命令 |
|------|------|
| 容器 | `ps`、`logs`、`exec`、`attach`、`cp`、`diff`、`inspect`、`port`、`stats`、`top`、`rename`、`update`、`wait` |
| 镜像 | `images`、`history`、`inspect`、`tag`、`rmi` |
| 构建 | `buildx`、`bake`、`builder` |
| 网络和数据卷 | `network`、`volume` |
| 多容器应用 | `compose` |
| 守护进程 | `info`、`version`、`events`、`system` |
| Swarm 集群 | `swarm`、`node`、`service`、`stack`、`secret`、`config` |

### 参考

* [官方文档](https://docs.docker.com/reference/cli/docker/)
