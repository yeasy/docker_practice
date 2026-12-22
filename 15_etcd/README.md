# 第十五章 Etcd 项目

etcd 是一个分布式键值数据库，常用于保存配置信息和实现服务发现，Kubernetes 也用它保存集群状态。本章介绍 etcd 的特点、安装、集群搭建和命令行工具。

> **版本说明：** 本章以 etcd 3.7 为准，示例使用 v3.7.5。etcd 项目同时维护最新的三个次版本，即 3.7、3.6 和 3.5；3.4 已于 2026 年 6 月停止维护。其他版本见 [etcd 发布页](https://github.com/etcd-io/etcd/releases)。

## 本章内容

* [简介](15.1_intro.md)
* [安装](15.2_install.md)
* [集群](15.3_cluster.md)
* [使用 etcdctl](15.4_etcdctl.md)
