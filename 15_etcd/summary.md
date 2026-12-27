## 本章小结

**etcd 用 Raft 算法在多个成员间复制键值数据，为分布式系统提供强一致的配置存储和服务发现。**

| 概念 | 要点 |
|------|------|
| **定位** | 分布式键值数据库，Kubernetes 用它保存集群状态 |
| **安装** | 可使用二进制文件、Docker 镜像或 Homebrew；`2379` 端口服务客户端，`2380` 端口用于成员通信 |
| **集群** | 建议配置 3 或 5 个投票成员。超过半数的投票成员可用时，集群才能写入 |
| **键空间** | 扁平结构，没有目录，可按前缀读取 |
| **etcdctl** | 访问运行中的服务：读写键值、管理成员、保存快照 |
| **etcdutl** | 直接处理数据文件：检查和恢复快照、离线整理碎片 |
| **安全** | 生产环境应启用 TLS 和客户端证书认证 |

### 延伸阅读

- [容器编排基础](../13_kubernetes_concepts/README.md)：Kubernetes 如何使用 etcd
- [部署 Kubernetes](../14_kubernetes_setup/README.md)：kubeadm 等工具会自动部署 etcd
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
