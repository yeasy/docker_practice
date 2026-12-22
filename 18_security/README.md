# 第十八章 安全

本章介绍 Docker 的安全机制，以及如何加固守护进程、容器和镜像。

## 容器安全的本质

容器共享宿主机内核，隔离性弱于拥有独立内核的虚拟机，因此需要组合多种机制来限制容器的权限。

图 18-1 用蓝色标出两者的隔离边界。

![虚拟机以虚拟机管理程序为隔离边界，容器以宿主机内核的多种机制为隔离边界](./_images/container-isolation.svg)

图 18-1：虚拟机与容器的隔离边界

## 本章内容

* [内核命名空间](18.1_kernel_ns.md)
  * 命名空间的安全作用与局限、近年的逃逸漏洞，以及 User Namespace 的配置。

* [控制组](18.2_control_group.md)
  * 通过 Cgroups 限制资源用量，防止资源耗尽攻击。

* [服务端防护](18.3_daemon_sec.md)
  * API 和 Socket 的访问控制、Rootless 模式与授权插件。

* [内核能力机制](18.4_kernel_capability.md)
  * 用 Linux Capabilities 精细控制容器权限。

* [其他安全特性](18.5_other_feature.md)
  * 系统调用过滤（Seccomp）与强制访问控制（AppArmor / SELinux）。

* [镜像安全](18.6_image_security.md)
  * 漏洞扫描、SBOM、签名验证，以及 CI/CD 集成。

## 安全扫描清单

部署前检查：

| 检查项 | 命令/方法 |
|--------|----------|
| 漏洞扫描 | 使用 `trivy image` 或 `docker scout cves` |
| 非 root 运行 | 检查 Dockerfile 中的 `USER` 或 `--user` 参数 |
| 资源限制 | 检查 `-m`、`--cpus` 和 `--pids-limit` 参数 |
| 只读文件系统 | 检查 `--read-only` |
| 无特权模式 | 确认没有 `--privileged` |
| 最小能力 | 检查 `--cap-drop ALL` 及添加的能力 |
| 禁止提权 | 检查 `--security-opt no-new-privileges` |
| Docker Socket | 确认没有挂载 `/var/run/docker.sock` |
| 网络隔离 | 检查容器所在的网络和发布的端口，见 [9.6 网络隔离](../09_network/9.6_network_isolation.md) |
| 敏感信息 | 确认镜像和环境变量中没有明文密码 |
