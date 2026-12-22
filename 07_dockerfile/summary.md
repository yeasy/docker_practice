## 本章小结

**Dockerfile 的每条指令都要考虑两件事：它改变了哪一层，以及它在构建时还是运行时生效。** 前者决定镜像大小和缓存能否复用，后者决定变量、端口和启动命令的行为。各指令的要点如下，其中 `FROM` 在 [4.5 节](../04_image/4.5_build.md)介绍。

| 指令 | 作用 | 关键要点 |
|------|------|---------|
| **FROM** | 指定基础镜像 | 必须是第一条构建指令；只有全局 `ARG` 能写在它之前 |
| **RUN** | 在新层执行命令 | 相关命令写在同一条中，并在同一层清理缓存；管道启用 `pipefail` |
| **COPY** | 复制文件 | 普通复制优先使用；`--from` 可从其他阶段或镜像复制 |
| **ADD** | 更高级的复制 | 自动解压本地 tar；下载 URL 时用 `--checksum` 校验 |
| **CMD** | 默认命令或参数 | 使用 exec 格式；会被 `docker run` 的参数替换 |
| **ENTRYPOINT** | 容器入口点 | 固定启动程序，CMD 作为默认参数；入口脚本用 `exec` 启动应用 |
| **ENV** | 设置环境变量 | 构建时 + 运行时均生效 |
| **ARG** | 构建参数 | 仅构建时生效，FROM 后需重新声明 |
| **VOLUME** | 定义匿名卷 | 先写入初始文件再声明；空卷会复制镜像内容，绑定挂载会遮住它 |
| **EXPOSE** | 声明端口 | 仅文档作用，不自动映射 |
| **WORKDIR** | 指定工作目录 | 替代 `RUN cd`，目录不存在会自动创建 |
| **USER** | 指定运行用户 | 用户名必须已存在；在脚本中切换用户时用 `setpriv` 或 `gosu` |
| **HEALTHCHECK** | 健康检查 | Docker 只标记状态，不会重启不健康的容器 |
| **ONBUILD** | 延迟执行指令 | 只继承一次，不可级联 |
| **LABEL** | 添加元数据 | 推荐 OCI 标准标签，替代 MAINTAINER |
| **SHELL** | 更改默认 shell | 只影响 shell 格式的指令；所选 shell 必须在镜像中 |

[多阶段构建](7.17_multistage_builds.md)把编译环境和运行环境分开，最终镜像只包含运行所需的文件；[Laravel 实战](7.18_multistage_builds_laravel.md)用四个阶段构建了应用和 nginx 两个镜像。

### 生产镜像快速检查清单

发布生产镜像之前，逐条检查：

- [ ] 基础镜像固定到具体版本和摘要，并有定期更新的安排
- [ ] 使用了多阶段构建，最终镜像不含编译工具链
- [ ] 以非 root 用户运行（`USER` 指令）
- [ ] `COPY` 优先于 `ADD`，且仅复制必要文件
- [ ] `apt-get update`、`apt-get install` 和清理索引写在同一条 `RUN` 中
- [ ] 密码、token 没有出现在 `ENV`、`ARG` 和复制的文件中
- [ ] 设置了 `HEALTHCHECK`（部署到 Kubernetes 时改用探针）
- [ ] 使用了 `.dockerignore` 排除 `.git`、`node_modules` 等无关文件
- [ ] 构建出的镜像使用具体版本号或 commit hash 作为标签，而非 `latest`

> 更完整的编写指南见[附录：Dockerfile 最佳实践](../appendix/best_practices.md)。

### 延伸阅读

- [使用 Dockerfile 定制镜像](../04_image/4.5_build.md)：Dockerfile 入门
- [多阶段构建](7.17_multistage_builds.md)：优化镜像大小
- [Dockerfile 最佳实践](../appendix/best_practices.md)：编写指南
- [安全](../18_security/README.md)：容器安全实践
- [Compose 模板文件](../11_compose/11.5_compose_file.md)：Compose 中的配置

---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
