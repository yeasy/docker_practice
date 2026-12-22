## 服务端命令 - dockerd

### 使用说明

`dockerd` 的选项会随版本变化，应以目标机器上 `dockerd --help` 的输出为准。

长期生效的设置建议写入配置文件 `daemon.json`。同一选项不能同时出现在命令行和配置文件中，否则守护进程无法启动。修改后可以先运行 `dockerd --validate --config-file=/etc/docker/daemon.json` 检查配置，再重启守护进程。

### 常用选项：Docker Engine 29.x

* `--config-file="/etc/docker/daemon.json"`：指定守护进程的配置文件路径；
* `--validate`：检查配置文件后退出，不启动守护进程；
* `--data-root=""`：Docker 数据目录，默认为 `/var/lib/docker`；使用 containerd 镜像存储时，镜像和容器快照默认保存在 `/var/lib/containerd`，不受此选项影响；
* `-H, --host=[]`：指定守护进程的监听地址（Unix 套接字或 TCP）；
* `-D, --debug`：启用调试模式；
* `-l, --log-level="debug|info|warn|error|fatal"`：日志级别，默认为 `info`；
* `-G, --group=""`：Unix 套接字所属的用户组，默认为 `docker`；
* `--containerd=""`：指定 containerd 的 gRPC 地址；
* `--exec-opt=[]`：运行时执行选项（如 cgroup 驱动）；
* `--default-ulimit=[]`：设置容器默认的 ulimit；
* `--dns=[]` / `--dns-search=[]` / `--dns-opt=[]`：容器的 DNS 配置；
* `--registry-mirror=[]`：Docker Hub 的镜像加速地址；
* `--insecure-registry=[]`：允许以 HTTP 或不受信任的证书访问指定的 Registry；
* `--firewall-backend=""`：防火墙后端，可选 `iptables` 或 `nftables`（后者为实验特性）；
* `--iptables=true|false` / `--ip-forward=true|false` / `--ip-masq=true|false`：是否由 Docker 管理防火墙规则、启用 IP 转发、为默认网桥启用地址伪装，默认均为是；
* `--ipv6=true|false`：是否为默认网桥启用 IPv6，默认为否；自定义网络使用 `docker network create --ipv6`；
* `-s, --storage-driver=""` / `--storage-opt=[]`：存储驱动及参数；
* `--log-driver=""` / `--log-opt=[]`：容器日志驱动与参数，驱动默认为 `json-file`；
* `--authorization-plugin=[]`：鉴权插件；
* `--selinux-enabled=true|false`：启用 SELinux 集成（依赖发行版策略）；
* `--userns-remap=...`：用户命名空间映射；
* `--tls` / `--tlscacert` / `--tlscert` / `--tlskey` / `--tlsverify`：TLS 配置，守护进程监听 TCP 地址时应启用 `--tlsverify`。

### 已移除的选项

旧教程中的以下选项已经移除，在 29.x 中使用会导致守护进程无法启动：

* `-g, --graph`：23.0 版移除，改用 `--data-root`；
* `--cluster-store` / `--cluster-advertise` / `--cluster-store-opt`：23.0 版移除；
* `--disable-legacy-registry`：19.03 版移除。

### 参考

* [官方文档](https://docs.docker.com/reference/cli/dockerd/)
