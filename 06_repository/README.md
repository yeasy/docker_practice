# 第六章 访问仓库

仓库 (`Repository`) 是集中存放镜像的地方。

与之容易混淆的是注册服务器 (`Registry`)。注册服务器是管理仓库的服务，一个注册服务器上可以有多个仓库，每个仓库可以存放同一镜像的多个版本，用标签区分。例如在 `docker.io/library/ubuntu` 中，`docker.io` 是注册服务器地址，`library/ubuntu` 是仓库名。

大部分时候，并不需要严格区分这两个概念。

## 版本号说明

- **Distribution（Docker Registry）**：本章使用 Distribution 3.x，即 `registry:3` 镜像。它的默认配置文件路径与 2.x 不同，从 `registry:2` 升级时需要相应调整。
- **Nexus 3**：本章使用 `sonatype/nexus3:3.99.2`。
- **镜像标签**：推送到仓库的镜像应写明版本号（如 `myapp:v1.0.0`），不要依赖 `latest`。

## 何时需要私有仓库

**开源项目或个人学习**：Docker Hub 的公开仓库已经够用，不必自建。

**开发团队**：镜像中包含不能公开的代码，或者需要访问控制和审计时，应使用私有仓库。云厂商提供的托管镜像仓库无需自行运维，也可以自行部署 Harbor 等方案。

**企业级部署**：除访问控制外，还要考虑高可用、备份和灾难恢复，宜选择功能更完整的 Harbor 或 Nexus 3，不要只部署一个简单的 Registry。注意 Nexus 3 的高可用部署只在付费的 Pro 版中提供。

本章依次介绍：

- Docker Registry：最小化部署，适合本机实验
- 私有仓库高级配置：为 Registry 添加认证和 HTTPS
- Nexus 3：统一管理镜像和其他软件包，支持权限管理

## 本章内容

* [Docker Hub](6.1_dockerhub.md)
* [私有仓库](6.2_registry.md)
* [私有仓库高级配置](6.3_registry_auth.md)
* [Nexus 3](6.4_nexus3_registry.md)
