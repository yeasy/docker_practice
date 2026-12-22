# 第十四章 部署 Kubernetes

Kubernetes 可以运行在本地主机（Ubuntu、Debian、RHEL、CentOS Stream、Fedora 等）上，也可以直接使用云服务（[腾讯云 TKE](https://cloud.tencent.com/product/tke)、[阿里云 ACK](https://cn.aliyun.com/product/ack)、[百度云](https://cloud.baidu.com/product/cce.html)等）。

本章以 Kubernetes 1.38 为准，介绍以下部署方式和管理工具；部分工具尚不支持 1.38，相应小节会注明其支持的版本。

* [使用 kubeadm 部署（CRI 使用 containerd）](14.1_kubeadm.md)
  * Kubernetes 也支持 CRI-O 等符合 CRI 的运行时；本章以 containerd 为主。
* [使用 kubeadm 部署（使用 Docker）](14.2_kubeadm-docker.md)
* [在 Docker Desktop 使用](14.3_docker-desktop.md)
* [Kind - Kubernetes IN Docker](14.4_kind.md)
* [K3s - 轻量级 Kubernetes](14.5_k3s.md)
* [一步步部署 Kubernetes 集群](14.6_systemd.md)
* [可视化管理界面：Headlamp 与历史 Dashboard](14.7_dashboard.md)
* [Kubernetes 命令行 kubectl](14.8_kubectl.md)

企业生产环境中还有两个常见的部署工具：

* **[KubeKey](https://github.com/kubesphere/kubekey)**：KubeSphere 社区开源的集群部署工具，已通过 CNCF Kubernetes 一致性认证，支持在线和离线部署单节点、多节点及高可用集群。
* **[RKE2](https://docs.rke2.io/)**：SUSE Rancher 出品的安全加固型 Kubernetes 发行版，默认配置可通过大多数 CIS 基准检查，支持 SELinux，并默认定时创建 etcd 快照，适合对安全合规要求较高的场景。
