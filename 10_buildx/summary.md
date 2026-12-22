## 本章小结

**Buildx 以 BuildKit 为引擎，在沿用 `docker build` 用法的同时，支持缓存与密钥挂载、批量构建、多架构镜像和构建证明。**

| 概念 | 要点 |
|------|------|
| **BuildKit** | Docker 23.0 起 Linux 镜像的默认构建引擎 |
| **缓存挂载** | `RUN --mount=type=cache` 复用依赖下载缓存，只能用于提高性能 |
| **Secret 挂载** | `RUN --mount=type=secret` 传递密钥，不写入镜像层 |
| **buildx build** | `docker build` 是它的别名；构建结果是否加载到本地取决于 driver |
| **构建检查** | `--check` 只检查 Dockerfile 与构建参数，不执行构建 |
| **bake** | 从 HCL、JSON 或 Compose 文件读取目标，一次构建多个镜像 |
| **构建证明** | 来源证明默认添加，SBOM 通过 `--sbom=true` 生成；经典镜像存储不支持 |
| **多架构构建** | `--platform` 指定多个目标架构 |
| **Manifest List** | 多架构镜像的索引，每一项指向一个架构的镜像 |

### 延伸阅读

- [Dockerfile 指令详解](../07_dockerfile/README.md)：Dockerfile 编写基础
- [多阶段构建](../07_dockerfile/7.17_multistage_builds.md)：优化镜像体积
- [Dockerfile 最佳实践](../appendix/best_practices.md)：编写高效 Dockerfile
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
