# 第十九章 容器监控与日志

容器随时可能被重建，只存在容器内的日志和运行状态也会随之丢失。本章以 Docker 和 Compose 环境为例，介绍如何集中采集指标与日志，并据此告警和排查性能问题。Kubernetes 通常改用 Prometheus Operator 和以 DaemonSet 部署的日志采集器，本章不展开。

## 本章内容

* [19.1 Prometheus](19.1_prometheus.md)
  * 用 Prometheus、Grafana、node-exporter 和 cAdvisor 采集并展示指标，用 Alertmanager 发送告警。

* [19.2 EFK 日志套件](19.2_elk.md)
  * 用 Fluentd、Elasticsearch 和 Kibana 收集、检索日志，并自动删除过期索引。

* [19.3 容器性能优化与故障诊断](19.3_performance_optimization.md)
  * 用指标和命令行工具定位 OOM、CPU 限流与网络问题，并减小镜像体积。
