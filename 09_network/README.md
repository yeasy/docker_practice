# 第九章 网络配置

本章介绍容器之间、容器与宿主机、容器与外部网络如何通信，以及如何隔离它们。

## 概述

在 Linux 上，Docker 启动时会创建默认网桥 `docker0`，未指定网络的容器都连接到它：

![容器 A 和容器 B 通过 veth 对连接宿主机的 docker0 网桥，访问互联网的流量经宿主机转发，从物理网卡 eth0 发出](./_images/bridge-overview.svg)

## 本章内容

* [配置 DNS](9.1_dns.md)
* [网络类型](9.2_network_types.md)
* [自定义网络](9.3_custom_network.md)
* [容器互联](9.4_container_linking.md)
* [外部访问容器](9.5_port_mapping.md)
* [网络隔离](9.6_network_isolation.md)
* [高级网络配置](9.7_advanced_networking.md)
