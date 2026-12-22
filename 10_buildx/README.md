# 第十章 Docker Buildx

Docker Buildx 是一个 Docker CLI 插件，使用 [Moby BuildKit](10.1_buildkit.md) 构建镜像。它沿用 `docker build` 的用法，并增加了多平台构建、批量构建和构建证明等功能。

> Buildx 自 Docker 19.03 起可用，Docker 23.0 起 BuildKit 成为 Linux 镜像的默认构建引擎。本章以 Docker Engine 29 为准。

## 本章内容

* [使用 BuildKit 构建镜像](10.1_buildkit.md)
* [使用 Buildx 构建镜像](10.2_buildx.md)
* [构建多种系统架构支持的 Docker 镜像](10.3_multi-arch-images.md)

> **构建证明与镜像存储**：在支持构建证明（attestation）的环境中，BuildKit 默认为镜像添加 `mode=min` 级别的来源证明（Provenance）；软件物料清单（SBOM）需通过 `--sbom=true` 显式开启。两者都以 manifest 的形式附着在 **镜像索引 (Image Index)** 上。
> Docker Engine 29 起**新安装场景**默认启用的 containerd image store 可以在本地保存镜像索引，经典存储后端（Classic Store）则不支持构建证明。镜像推送到仓库后，可用 `docker buildx imagetools inspect` 查看仓库中的元数据，无需拉取完整镜像。
