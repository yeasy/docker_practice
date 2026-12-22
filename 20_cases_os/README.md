# 第二十章 实战案例 - 操作系统

操作系统镜像多用作构建其他镜像的基础。选定哪一个，就决定了可用的软件包、镜像体积和安全更新的期限。本章依次介绍 BusyBox、Alpine、Debian、Ubuntu、CentOS 和 Fedora 镜像，并说明 CentOS Linux 停止维护后可用的替代镜像。

## 版本说明

- 示例使用主版本或次版本标签，如 `alpine:3.24`、`ubuntu:26.04`。不使用 `latest`，因为它会随新版本发布指向另一个系统版本。
- 标签固定后，镜像内容仍会随安全更新变化。生产环境应固定到具体版本和摘要 (digest)，并定期更新。

## 常用操作系统镜像对比

表中大小是 linux/amd64 镜像压缩后的下载量，取自 Docker Hub，解压后占用的磁盘空间更大。

| 镜像 | 压缩后大小 | C 库 | 包管理器 | 适用场景 |
|------|------|------|--------|------|
| `busybox:1.38` | 2.2 MB | glibc | 无 | 临时调试、运行静态编译的程序 |
| `alpine:3.24` | 3.9 MB | musl | `apk` | 对体积敏感、依赖支持 musl 的应用 |
| `debian:13-slim` | 29.9 MB | glibc | `apt` | 通用应用 |
| `ubuntu:26.04` | 42.2 MB | glibc | `apt` | 通用应用，需要较长维护期 |
| `almalinux:10` | 69.4 MB | glibc | `dnf` | 需要与 RHEL 兼容的应用 |
| `fedora:45` | 71.9 MB | glibc | `dnf` | 需要较新软件版本的开发和测试 |

选择时先看依赖：应用或其依赖只提供 glibc 二进制时，不要选 Alpine。依赖满足后，选预装软件较少的镜像，下载更快，需要修补的漏洞也更少。最后核对维护期，在基础镜像停止维护之前完成升级。

## 章节内容导航

* [Busybox](20.1_busybox.md) — 集成常用命令的精简工具箱
* [Alpine](20.2_alpine.md) — 使用 musl libc 的轻量级发行版
* [Debian Ubuntu](20.3_debian.md) — 使用 glibc 和 `apt` 的通用发行版
* [CentOS Fedora](20.4_centos.md) — RHEL 系发行版，以及 CentOS Linux 的替代镜像
* [本章小结](summary.md)
