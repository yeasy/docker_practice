## 附录五：如何调试 Docker

### 开启 Debug 模式

在 Linux 上，将以下内容写入守护进程的配置文件 `/etc/docker/daemon.json`。文件已有其他配置时，只添加 `debug` 一项。

```json
{
  "debug": true
}
```
向守护进程发送 `SIGHUP` 信号，使其重新加载配置，无须重启。

```bash
$ sudo kill -SIGHUP $(pidof dockerd)
```
此后 dockerd 会输出更详细的日志。使用 systemd 的发行版可以这样查看：

```bash
$ sudo journalctl -u docker.service -f
```
Docker Desktop 用户应在设置的 Docker Engine 页面中修改配置。

### 检查内核日志

容器进程因内存不足被终止，或网桥、存储驱动出现异常时，内核日志中通常有相应记录。

```bash
$ sudo dmesg -T | grep -i 'out of memory'
$ sudo dmesg -T | grep -i -E 'docker|veth|overlay'
```

### Docker 不响应时处理

向 dockerd 发送 `SIGUSR1` 信号，它会把所有 goroutine 的堆栈写入文件，并在日志中给出文件路径。该信号不会终止守护进程。

```bash
$ sudo kill -SIGUSR1 $(pidof dockerd)
$ sudo journalctl -u docker.service | grep -i 'goroutine stacks'
```

### 重置 Docker 本地数据

如果只是需要释放空间，应优先使用以下命令。它会删除已停止的容器、未使用的网络、虚悬镜像和未使用的构建缓存，默认不删除数据卷。

```bash
$ docker system prune
```
Docker Desktop 用户可以在 Troubleshoot 页面中恢复出厂设置。

在 Linux 上，先查看 Docker 的数据目录（`Docker Root Dir`）、`Live Restore Enabled` 和运行中的容器。

```bash
$ docker info
$ docker ps
```

Docker 和 containerd 可以分别配置[数据目录](https://docs.docker.com/engine/daemon/#daemon-data-directory)。启用 [live restore](https://docs.docker.com/engine/daemon/live-restore/) 后，即使 Docker 已停止，容器也可能还在运行。目录不明、启用了 live restore，或 Kubernetes 等程序共用 containerd 时，到此为止。不要停止 containerd，也不要删除这两个目录。

在独占且空闲的实验虚拟机上，如需彻底重置，先将[数据卷备份](../08_data/8.1_volume.md)和配置文件保存到机外。在新虚拟机上恢复，核对应用数据。备份、恢复和核对都成功后，才可回收旧虚拟机。

### 常见故障排查

#### 容器启动失败

如果容器启动后立即退出，先用 `docker logs <容器>` 查看输出，再根据 `docker ps -a` 显示的退出码判断原因。

* **退出码 1**：应用程序报错退出，常见原因是配置错误或依赖缺失。
* **退出码 126**：命令存在但无法执行，通常是文件缺少执行权限。
* **退出码 127**：找不到命令，应检查 `ENTRYPOINT` 和 `CMD` 指定的程序是否存在。
* **退出码 137**：主进程被 `SIGKILL` 终止，可能是内存不足，也可能是执行了 `docker kill` 或停止超时。运行以下命令，输出 `true` 说明发生过内存不足，应检查应用的内存用量，并调整 `--memory` 限制。

  ```bash
  $ docker inspect --format '{{.State.OOMKilled}}' <容器>
  ```

#### 网络连接问题

##### 容器内部无法联网

1. 在容器内用 `ping 8.8.8.8` 测试连通性，用 `nslookup docker.com` 测试域名解析。精简镜像可能没有这些工具。
2. 只有域名解析失败时，检查 `/etc/docker/daemon.json` 中的 DNS 配置。
3. 两项都失败时，检查宿主机防火墙（iptables、nftables 或 firewalld）是否拦截了转发。

##### 端口映射不通

1. 用 `docker port <容器>` 确认映射关系，用 `sudo ss -tnlp` 确认宿主机端口正在监听。
2. 确认应用在容器内监听 `0.0.0.0`，而不是 `127.0.0.1`。监听 `127.0.0.1` 时，只有同一网络命名空间内的进程才能访问，端口映射不会生效。

#### 镜像拉取失败

* **connection refused**：检查网络和代理设置。
* **not found**：检查镜像名称和标签的拼写。
* **EOF 或 timeout**：网络不稳定，可以重试或配置[镜像加速器](../03_install/3.9_mirror.md)。
