# Chapter 14 Deploying Kubernetes

Kubernetes currently runs in a wide range of environments, including local hosts (Ubuntu, Debian, CentOS, Fedora, and others) and cloud services ([Tencent Cloud TKE](https://cloud.tencent.com/product/tke), [Alibaba Cloud ACK](https://cn.aliyun.com/product/ack), [Baidu Cloud](https://cloud.baidu.com/product/cce.html), and others).

You can deploy Kubernetes in several ways. The following sections cover each method in detail.

* [Deploy with kubeadm (Using containerd as the CRI Runtime)](14.1_kubeadm.md)
  * Kubernetes also supports other CRI-compliant runtimes, such as CRI-O. This chapter focuses on containerd.
* [Deploy with kubeadm (Using Docker)](14.2_kubeadm-docker.md)
* [Run Kubernetes in Docker Desktop](14.3_docker-desktop.md)
* [Kind - Kubernetes IN Docker](14.4_kind.md)
* [K3s - Lightweight Kubernetes](14.5_k3s.md)
* [Deploy a Kubernetes Cluster Step by Step](14.6_systemd.md)
* [Graphical Management Interfaces: Headlamp and the Legacy Dashboard](14.7_dashboard.md)
* [The Kubernetes Command-Line Tool kubectl](14.8_kubectl.md)

Two other deployment tools are common in enterprise production environments.

* **[KubeKey](https://github.com/kubesphere/kubekey)** is a CNCF-certified, open-source cluster deployment tool from the KubeSphere community. A single command can deploy a highly available cluster on bare metal. Built-in support for containerd and multiple Linux distributions makes it a good fit for teams that need to set up a private Kubernetes cluster quickly.
* **[RKE2](https://docs.rke2.io/)** is a security-hardened Kubernetes distribution from SUSE Rancher. It enables CIS Benchmark compliance, SELinux support, and automatic etcd snapshots by default, making it suitable for enterprises with strict security auditing requirements.
