# 第十七章 容器其他生态

本章介绍 Docker 之外的常用容器工具与运行时。各项目更新较快，使用前应查阅官方发布说明，确认版本兼容性。

## 本章内容

* [Fedora CoreOS 简介](17.1_coreos_intro.md)
  * 自动更新的最小化容器操作系统。

* [Fedora CoreOS 安装](17.2_coreos_install.md)
  * 编写 Butane 配置，并用它完成安装。

* [Podman](17.3_podman.md)
  * 无守护进程、命令行与 Docker 兼容的容器引擎。

* [Buildah](17.4_buildah.md)
  * 可用 Dockerfile 或 Shell 脚本构建镜像的工具。

* [Skopeo](17.5_skopeo.md)
  * 在镜像仓库之间检查和复制镜像的工具。

* [containerd](17.6_containerd.md)
  * Docker 和许多 Kubernetes 集群使用的容器运行时。

* [安全容器运行时](17.7_secure_runtime.md)
  * 用虚拟机或用户态内核加强隔离的方案，包括 Kata Containers 和 gVisor。

* [WebAssembly](17.8_wasm.md)
  * Wasm 与容器的区别，以及通过 containerd 运行 Wasm 的方法。

## Docker 的相关产品

除本书介绍的 Engine、Buildx 和 Compose 外，Docker 公司还提供以下功能与服务，本章不展开：

* [Docker Model Runner](https://docs.docker.com/ai/model-runner/)：在 Docker Desktop 或 Docker Engine 中运行本地 AI 模型，提供与 OpenAI、Ollama 兼容的 API。
* [Docker Build Cloud](https://docs.docker.com/build-cloud/)：在云端 BuildKit 上构建镜像，并在团队内共享构建缓存。
* [Docker Offload](https://docs.docker.com/offload/)：把容器的构建和运行转移到云端，适合无法使用嵌套虚拟化的开发环境。
* [Enhanced Container Isolation](https://docs.docker.com/desktop/enterprise/hardened-desktop/enhanced-container-isolation/)：Docker Desktop 企业功能，通过用户命名空间、限制敏感挂载和拦截系统调用加强容器隔离。
