## 本章小结

**Docker 把应用及其依赖打包成镜像，让开发、测试和生产环境运行同一份交付物。**

- 用 Dockerfile 描述镜像，`docker build` 构建镜像，`docker run` 启动容器，构成最基本的工作流程。
- 容器共享宿主机内核，依靠 Namespace、Cgroups 和 Union FS 实现资源隔离、资源限制和分层存储。与虚拟机相比，容器通常启动更快、开销更小，但隔离性较弱。
- Docker 推动了容器格式和运行时的标准化 (OCI)，带动了容器生态的发展。
- 镜像便于持续交付、迁移和部署微服务；需要强隔离或特殊内核的应用、传统 Windows 应用和桌面应用，不宜首选容器。

---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
