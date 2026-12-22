## 本章小结

Docker 由 dockerd 接收请求，经 containerd 和 shim 调用 runc 创建容器。隔离、资源限制和分层存储依靠以下内核机制：

| 技术 | 作用 | 要点 |
|------|------|------|
| **Namespace** | 资源隔离 | 默认创建 PID、NET、MNT、UTS、IPC；cgroup v2 主机上还有 Cgroup，Engine 29.5 起在支持的内核上还有 Time；USER 默认**不**启用 |
| **Cgroups** | 资源限制 | 限制 CPU、内存、磁盘 I/O、进程数，默认不设限制 |
| **Union FS** | 分层存储 | 只读镜像层加可写容器层，修改时写时复制；Engine 29 新安装默认使用 containerd 镜像存储，升级的环境继续使用 overlay2 |

| Namespace | 隔离内容 | 一句话说明 |
|-----------|---------|-----------|
| PID | 进程 ID | 容器有自己的进程树 |
| NET | 网络 | 容器有自己的 IP 和端口，bridge 网络通过 veth pair 接入网桥 |
| MNT | 文件系统 | 容器有自己的根目录 |
| UTS | 主机名 | 容器有自己的 hostname |
| IPC | 进程间通信 | 容器间 IPC 隔离 |
| USER | 用户 ID | 启用 `userns-remap` 后，容器 root 映射为宿主机非特权用户 |

| 资源 | 限制参数 | 示例 |
|------|---------|------|
| **内存** | `-m` | `-m 512m` |
| **CPU 用量上限** | `--cpus` | `--cpus=1.5` |
| **CPU 绑定** | `--cpuset-cpus` | `--cpuset-cpus="0,1"` |
| **磁盘 I/O** | `--device-write-bps` | `--device-write-bps /dev/sda:10mb` |
| **进程数** | `--pids-limit` | `--pids-limit=100` |

### 延伸阅读

- [安全](../18_security/README.md)：容器安全实践
- [镜像](../02_basic_concept/2.1_image.md)：理解镜像分层
- [容器](../02_basic_concept/2.2_container.md)：容器存储层
- [构建镜像](../04_image/4.5_build.md)：Dockerfile 层的创建
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
