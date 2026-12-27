## 本章小结

| 平台 | 推荐方式 | 说明 |
|------|---------|------|
| **Ubuntu/Debian** | Docker 官方 APT 仓库 | 先卸载发行版自带的冲突软件包 |
| **Fedora、CentOS Stream、Rocky Linux、AlmaLinux** | Docker 官方 RPM 仓库 | 各发行版使用不同的仓库地址，安装后需手动启动服务 |
| **Raspberry Pi** | Docker 的 Debian 仓库 | 64 位系统使用 `arm64`，ARMv7 的 32 位系统使用 `armhf` |
| **离线环境** | 本地 RPM 包或本地仓库 | 联网机器与目标机的发行版、版本和架构须一致 |
| **macOS** | Docker Desktop | 规模较大的企业和政府机构需付费订阅 |
| **Windows 10/11** | Docker Desktop（默认使用 WSL 2） | 许可条件与 macOS 版相同 |

在 Linux 上，Docker 发布的端口可能绕过 `ufw` 和 `firewalld` 的规则。只供本机访问的端口应绑定到回环地址。`docker` 组成员可以取得 `root` 权限，只应把有权管理主机的用户加入该组。

### 安装后验证

```bash
$ docker version
$ docker run --rm hello-world
```

### 延伸阅读

- [镜像加速器](3.9_mirror.md)：解决国内拉取镜像慢的问题
- [开启实验特性](3.10_experimental.md)：启用守护进程的实验特性
- [Docker Hub](../06_repository/6.1_dockerhub.md)：官方镜像仓库
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
