# 第七章 Dockerfile 指令详解

## 什么是 Dockerfile

Dockerfile 是一个文本文件，其内包含了一条条的 **指令 (Instruction)**。其中，会修改文件系统的指令（如 `RUN`、`COPY`、`ADD`）通常会创建新层，而只修改镜像元数据的指令（如 `ENV`、`CMD`）不会新增文件系统层。每一条指令的内容，都是在描述该镜像应当如何构建。

在[第四章](../04_image/README.md)中，我们通过 `docker commit` 学习了镜像的构成。但是，手动 `commit` 只能作为临时修补，并不适合作为生产环境镜像的构建方式。

使用 Dockerfile 构建镜像有以下优势：

*   **自动化**：可以通过 `docker build` 命令自动构建镜像。
*   **可重复性**：构建步骤以文本形式保存，任何人都可以重复同样的过程。若要每次得到相同的内容，还需固定基础镜像和软件包的版本。
*   **版本控制**：Dockerfile 可以纳入版本控制系统（如 Git），便于追踪变更。
*   **透明性**：任何人都可以通过阅读 Dockerfile 了解镜像的构建过程。

## 按层设计镜像

Dockerfile 除了规定命令的执行顺序，还决定哪些改动落在同一层。编写时应注意三点：

- **合并相关命令**：`apt-get update` 与 `apt-get install` 写在同一条 `RUN` 中，避免安装时用到缓存里过期的软件包索引。
- **选择合适的指令**：复制文件时区分 `COPY` 与 `ADD`，启动应用时区分 `CMD` 与 `ENTRYPOINT`。
- **控制镜像大小**：缓存和临时文件要在产生它们的那一层里删除，留到后面的层再删，镜像不会变小。

## Dockerfile 基本结构

Dockerfile 一般分为四部分：基础镜像信息、元数据、镜像操作指令和容器启动时执行的指令。指定基础镜像的 `FROM` 已在 [4.5 节](../04_image/4.5_build.md)介绍。

注释以 `#` 开头，必须单独成行。写在指令后面的 `#` 会被当作参数，例如 `COPY . . # 复制源码` 会使构建失败；`RUN`、`CMD` 和 `ENTRYPOINT` 的 shell 格式例外，行尾的 `#` 由 Shell 按注释处理。

可运行 `docker buildx build --check` 校验的[完整 Dockerfile 示例](https://github.com/yeasy/docker_practice/blob/master/examples/validated/dockerfile/Dockerfile)与配套 `index.html` 保存在仓库中。它使用 `scratch`，因此结构检查不会解析远程基础镜像元数据。下面的围栏与该文件由测试强制保持一致。

<!-- canonical-example: dockerfile -->
```dockerfile
FROM scratch

COPY index.html /index.html
```

### 指令详解

本章将详细讲解 Dockerfile 中的各个指令：

*   [RUN 执行命令](7.1_run.md)
*   [COPY 复制文件](7.2_copy.md)
*   [ADD 更高级的复制文件](7.3_add.md)
*   [CMD 容器启动命令](7.4_cmd.md)
*   [ENTRYPOINT 入口点](7.5_entrypoint.md)
*   [ENV 设置环境变量](7.6_env.md)
*   [ARG 构建参数](7.7_arg.md)
*   [VOLUME 定义匿名卷](7.8_volume.md)
*   [EXPOSE 暴露端口](7.9_expose.md)
*   [WORKDIR 指定工作目录](7.10_workdir.md)
*   [USER 指定当前用户](7.11_user.md)
*   [HEALTHCHECK 健康检查](7.12_healthcheck.md)
*   [ONBUILD 为他人作嫁衣裳](7.13_onbuild.md)
*   [LABEL 为镜像添加元数据](7.14_label.md)
*   [SHELL 指令](7.15_shell.md)

### 高级特性

本章还将介绍 Dockerfile 的高级特性：

*   [多阶段构建](7.17_multistage_builds.md)
*   [多阶段构建实战：Laravel 应用](7.18_multistage_builds_laravel.md)

### 参考与最佳实践

*   [参考文档](7.16_references.md)

## 使用 Dockerfile 构建镜像

构建镜像的基本命令格式为：

```bash
docker build [选项] <上下文路径/URL/->
```
例如，在 Dockerfile 所在目录执行：

```bash
docker build -t my-image:1.0 .
```

### 基础镜像的标签

- **本章示例**使用主版本或次版本标签，如 `ubuntu:24.04`、`node:24-alpine`、`nginx:1.30-alpine`。用 `docker build --pull` 重新构建时，会取得该版本系列的最新补丁。
- **不使用 `latest`，也不省略标签**（省略即为 `latest`）。它可能跨主版本变化，使构建突然失败或行为改变。
- **生产环境**固定到具体版本并附上摘要，如 `nginx:1.30.9@sha256:<摘要>`，使每次构建使用同一个基础镜像。固定后不会自动获得安全更新，需要定期修改版本并重新构建，可以借助 Dependabot、Renovate 等工具。

部署服务镜像时的标签选择见[第五章](../05_container/README.md)。
