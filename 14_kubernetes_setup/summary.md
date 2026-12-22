## 本章小结

**生产集群通常用 kubeadm 或成熟的发行版部署，本地开发和测试可以选用 Docker Desktop、Kind 或 K3s。**

| 部署方式 | 适用场景 | 特点 |
|---------|---------|------|
| **kubeadm + containerd** | 生产环境 | 官方的集群部署工具，需自行安装 CNI 插件 |
| **kubeadm + Docker** | 维护历史环境 | 需额外安装 cri-dockerd |
| **Docker Desktop** | 本地开发 | 在设置页面启用，可选单节点或多节点 |
| **Kind** | 本地测试、CI | 用容器作为节点，创建和删除快 |
| **K3s** | 边缘计算、物联网 | 单个二进制文件，资源占用少 |
| **手动部署** | 学习原理 | 用 systemd 逐个管理组件 |

集群建好后，日常操作使用 `kubectl`，需要图形界面时使用 Headlamp。

### 延伸阅读

- [容器编排基础](../13_kubernetes_concepts/README.md)：Kubernetes 核心概念
- [可视化管理界面](14.7_dashboard.md)：Headlamp 与历史 Dashboard 迁移参考
- [kubectl](14.8_kubectl.md)：命令行工具使用指南
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
