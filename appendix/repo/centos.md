## CentOS

### 基本信息

[CentOS](https://en.wikipedia.org/wiki/CentOS) 曾是流行的 Linux 发行版，由 Red Hat Enterprise Linux（RHEL）的源代码重新构建而成。

> ⚠️ **重要提示**：CentOS 8 已于 2021 年 12 月 31 日停止维护（EOL），CentOS 7 已于 2024 年 6 月 30 日停止维护。Docker Hub 上的 CentOS 官方镜像不再更新，已知的安全漏洞也不会修复。
>
> 新项目应改用以下发行版：
> - [Rocky Linux](https://hub.docker.com/r/rockylinux/rockylinux)：CentOS 创始人之一发起的社区项目，与 RHEL 兼容。
> - [AlmaLinux](https://hub.docker.com/_/almalinux)：由 AlmaLinux OS 基金会管理、CloudLinux 等公司赞助的发行版，与 RHEL 兼容。
> - [CentOS Stream](https://quay.io/repository/centos/centos)：RHEL 的上游开发分支，镜像发布在 Quay.io，适合提前测试与下一个 RHEL 次版本的兼容性，不建议用于生产环境。

旧镜像仍保留在 [Docker Hub 的 CentOS 官方镜像页](https://hub.docker.com/_/centos)，包含 CentOS 5～8 各版本，仅作历史归档。

### 使用方法

Rocky Linux 和 AlmaLinux 都在维护 8、9、10 三个主版本。以 Rocky Linux 9 为例：

```bash
$ docker run --name rocky -it rockylinux/rockylinux:9 bash
```
如果必须维护依赖 CentOS 7 的旧项目，仍可启动旧镜像：

```bash
$ docker run --name centos -it centos:7 bash
```

### Dockerfile

请到 [CentOS 官方镜像页](https://hub.docker.com/_/centos) 查看。
