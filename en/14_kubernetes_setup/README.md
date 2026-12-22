# Chapter 14. Deploying Kubernetes

Kubernetes can run on local hosts (Ubuntu, Debian, RHEL, CentOS Stream, Fedora, and others) or as a managed cloud service ([Tencent Cloud TKE](https://cloud.tencent.com/product/tke), [Alibaba Cloud ACK](https://cn.aliyun.com/product/ack), [Baidu Cloud](https://cloud.baidu.com/product/cce.html), and others).

This chapter is based on Kubernetes 1.38 and covers the following deployment methods and management tools. Some tools do not support 1.38 yet. Their sections state which versions they support.

* [Deploy with kubeadm (Using containerd as the CRI Runtime)](14.1_kubeadm.md)
  * Kubernetes also supports other CRI-compliant runtimes, such as CRI-O. This chapter focuses on containerd.
* [Deploy with kubeadm (Using Docker)](14.2_kubeadm-docker.md)
* [Run Kubernetes in Docker Desktop](14.3_docker-desktop.md)
* [kind — Kubernetes in Docker](14.4_kind.md)
* [K3s — Lightweight Kubernetes](14.5_k3s.md)
* [Deploy a Kubernetes Cluster Step by Step](14.6_systemd.md)
* [Graphical Management Interfaces: Headlamp and the Legacy Dashboard](14.7_dashboard.md)
* [The Kubernetes Command-Line Tool kubectl](14.8_kubectl.md)

Two other deployment tools are common in enterprise production environments.

* **[KubeKey](https://github.com/kubesphere/kubekey)** is an open-source cluster deployment tool from the KubeSphere community. It has passed the CNCF Kubernetes conformance certification and can deploy single-node, multi-node, and highly available clusters, online or offline.
* **[RKE2](https://docs.rke2.io/)** is a security-hardened Kubernetes distribution from SUSE Rancher. Its default configuration passes most CIS Benchmark controls. It supports SELinux and takes scheduled etcd snapshots by default, which suits environments with strict security and compliance requirements.
