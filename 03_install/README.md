# 第三章 安装 Docker

本章介绍如何在 Linux、macOS 和 Windows 10/11 上安装 Docker。各平台的完整说明见 Docker 官方[安装指南](https://docs.docker.com/get-started/get-docker/)。

Docker Engine 有 `stable` 和 `test` 两个更新频道。`test` 频道包含预发布版本，`test.docker.com` 脚本默认使用该频道，只应在测试环境中使用。

## 安装方式选择指南

### 生产环境 vs 开发环境

**生产服务器**从 Docker 官方 APT 或 RPM 仓库安装，便于固定版本，并通过包管理器获取安全更新。升级前先在测试环境验证。Docker Engine 由 Moby 项目维护者和社区支持，Docker 公司[不为它提供技术支持](https://docs.docker.com/engine/install/#support)。

**开发环境**按操作系统选择：

- Linux 同样优先使用官方仓库，一次性测试环境可以使用 `get.docker.com` 脚本；
- macOS 和 Windows 使用 Docker Desktop，规模较大的企业和政府机构需要付费订阅。

### 国内用户的网络优化建议

安装软件包和拉取镜像使用不同的服务器，需要分别配置：

- **安装软件包**：访问 `download.docker.com` 较慢时，可以改用[清华大学](https://mirrors.tuna.tsinghua.edu.cn/help/docker-ce/)、腾讯云（`https://mirrors.cloud.tencent.com/docker-ce`）等软件源镜像，把后文命令中的 `https://download.docker.com` 换成镜像地址。使用 RPM 仓库时，还要替换 `/etc/yum.repos.d/docker-ce.repo` 中的地址。各镜像覆盖的发行版和同步进度不同，安装前先确认其中有所需版本。
- **拉取镜像**：安装完成后，按 [3.9 镜像加速器](3.9_mirror.md)配置。

## 详细安装指南

* [Ubuntu](3.1_ubuntu.md)
* [Debian](3.2_debian.md)
* [Fedora](3.3_fedora.md)
* [CentOS](3.4_centos.md)（含 Rocky Linux、AlmaLinux）
* [Raspberry Pi](3.5_raspberry-pi.md)
* [Linux 离线安装](3.6_offline.md)
* [macOS](3.7_mac.md)
* [Windows 10/11](3.8_windows.md)
* [镜像加速器](3.9_mirror.md)
* [开启实验特性](3.10_experimental.md)
