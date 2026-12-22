# 第十三章 容器编排基础

Kubernetes 是 Google 发起的开源容器编排系统，可以运行在公有云和私有数据中心。用户声明应用的期望状态，Kubernetes 负责调度容器并管理其整个生命周期。

Kubernetes 的最小调度单位是 `Pod`。一个 Pod 包含一个或多个紧密协作的容器，它们共享网络命名空间和 IP，也可以共享存储卷。

在 Docker 中，一份 `docker-compose.yml` 可以同时描述应用及其对外端口；在 Kubernetes 中，`Deployment` 管理应用的 Pod 副本，`Service` 为这些 Pod 提供稳定的访问入口，`Ingress` 或 Gateway API 再把集群外的 HTTP 流量转发到 Service。

本章分为 5 节：

* [简介](13.1_intro.md)
* [基本概念](13.2_concepts.md)
* [架构设计](13.3_design.md)
* [高级特性](13.4_advanced.md)
* [实战练习](13.5_practice.md)
