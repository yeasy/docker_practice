# 第一章 Docker 简介

本章从一个小型 Web 应用入手，介绍 Docker 是什么、能解决哪些问题，以及它与虚拟机的区别。

> **版本提示**：本书内容及示例基于 **Docker Engine v29.x** 及以上版本。自 v29 起，全新安装的 Docker Engine 默认使用 `containerd` 镜像存储（containerd image store），取代传统镜像存储中的 graph driver；从旧版本升级的环境继续使用原有存储，需要手动切换。新的存储可以在本地保存多架构镜像，以及软件物料清单（SBOM）、构建来源（provenance）等证明信息。

## 本章内容

* [快速上手](1.1_quickstart.md)：构建一个镜像并运行容器。
* [什么是 Docker](1.2_what.md)：说明 Docker 与虚拟机的区别、所依赖的内核技术（Namespace、Cgroups、Union FS）和发展历史。
* [为什么要用 Docker](1.3_why.md)：从环境一致性、启动速度、资源占用、交付和迁移等方面说明 Docker 的优势，以及不适合使用的场景。

## 学习目标

学完本章后，你应能：

1. 说明 Docker 的基本原理，以及容器与虚拟机的区别。
2. 判断 Docker 能解决哪些开发和运维问题，哪些场景不宜使用。
3. 构建镜像，并用它运行一个简单的应用。
