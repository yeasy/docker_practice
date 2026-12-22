# 第四章 使用镜像

镜像是 Docker 的三大基本概念之一。

运行容器前，本地必须有对应的镜像；如果没有，Docker 会先从镜像仓库下载。

## 本章内容

* [从仓库获取镜像](4.1_pull.md)
* [列出镜像](4.2_list.md)
* [删除本地镜像](4.3_rm.md)
* [利用 commit 理解镜像构成](4.4_commit.md)
* [使用 Dockerfile 定制镜像](4.5_build.md)
* [其他制作镜像的方式](4.6_other.md)
* [镜像的实现原理](4.7_internal.md)

> **版本说明：镜像存储**
>
> Docker Engine 29 起，**全新安装**默认使用 **containerd 镜像存储**（containerd image store）；从旧版本升级的环境继续使用传统镜像存储，直到手动切换。containerd 镜像存储可以在本地保存多平台镜像，以及构建时附带的来源证明（provenance）和软件物料清单（SBOM）。镜像 ID 的含义和占用空间的计算方式也随之改变，见 [4.2 列出镜像](4.2_list.md)。本章的示例输出均以 containerd 镜像存储为准。
