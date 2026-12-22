## 本章小结

**使用 Kubernetes 时，用户声明应用的期望状态，控制平面负责调度和维持该状态，工作节点负责运行容器。**

| 概念 | 要点 |
|------|------|
| **Pod** | 最小调度单位，包含一个或多个共享网络、可共享存储卷的容器 |
| **Deployment** | 管理无状态应用的 Pod 副本，支持滚动更新和回滚 |
| **StatefulSet** | 管理有状态应用，提供稳定的网络标识和持久化存储 |
| **DaemonSet** | 在每个节点运行一个 Pod 副本，适用于日志、监控等场景 |
| **Job/CronJob** | 运行一次性或定时任务，失败时按设定次数重试 |
| **Service** | 为 Pod 提供稳定的网络访问入口和负载均衡 |
| **Gateway API/Ingress** | 按域名和路径路由 HTTP/HTTPS 流量，新项目建议用 Gateway API |
| **PV/PVC** | 使数据的生命周期独立于 Pod |
| **Namespace** | 划分资源名称的作用范围，配合 RBAC、配额和网络策略实现隔离 |
| **ConfigMap/Secret** | 管理配置与敏感信息 |
| **HPA** | 根据 CPU 等指标自动调整 Pod 数量 |
| **Pod Security Standards** | 按命名空间限制 Pod 的权限 |
| **Helm** | 以 Chart 打包、安装和回滚应用 |
| **控制平面节点** | 运行 API Server、Scheduler、Controller Manager，通常也运行 etcd |
| **工作节点** | 运行 kubelet、容器运行时，通常还有 kube-proxy |

### 延伸阅读

- [部署 Kubernetes](../14_kubernetes_setup/README.md)：搭建 Kubernetes 集群
- [Etcd](../15_etcd/README.md)：Kubernetes 使用的分布式存储
- [底层实现](../12_implementation/README.md)：容器技术原理
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
