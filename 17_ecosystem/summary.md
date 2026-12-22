## 本章小结

**镜像和运行时有统一的 OCI 规范，因此可以按用途组合不同工具，而不必替换已有的镜像。**

| 项目 | 用途 | 要点 |
|------|------|------|
| **Fedora CoreOS** | 容器操作系统 | 由 Ignition 在首次启动时配置，之后自动更新，可以回滚 |
| **Podman** | 运行和管理容器 | 无守护进程，支持 Rootless 和 Pod，用 Quadlet 接入 systemd |
| **Buildah** | 构建镜像 | 支持 Dockerfile，也可以用 Shell 脚本逐步构建 |
| **Skopeo** | 检查和复制镜像 | 直接操作镜像仓库，复制多平台镜像时使用 `--all` |
| **containerd** | 管理容器生命周期 | Docker Engine 的底层组件，也可以通过 CRI 直接供 Kubernetes 使用 |
| **Kata Containers、gVisor** | 加强隔离 | 分别使用轻量级虚拟机和用户态内核，适合运行不可信代码 |
| **Wasm** | 新型工作负载 | 与 Linux 容器互补，经 containerd shim 运行；Docker Desktop 的内置支持已弃用 |

### 延伸阅读

- [底层实现](../12_implementation/README.md)：容器技术的内核基础
- [安全](../18_security/README.md)：容器安全实践

---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
