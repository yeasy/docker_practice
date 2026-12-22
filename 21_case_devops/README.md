# 第二十一章 实战案例 - DevOps

DevOps 强调开发与运维协作，把构建、测试和部署交给自动化流程完成。持续集成与持续部署 (CI/CD) 流水线负责执行这些步骤，Docker 镜像是在其中传递的交付物：测试环境验证过的镜像，就是最后部署到生产环境的镜像。

本章先用 GitLab CI 说明从提交代码到部署的流程，再介绍 GitHub Actions 和 Drone 的配置方法，接着讲如何在 IDE 中使用容器化的开发环境，最后给出 Go、Rust、数据库和微服务的完整示例。

## 版本说明

- GitHub Actions 示例使用主版本标签（如 `actions/checkout@v7`），生产流水线应固定到完整 commit SHA，理由见 21.2.3 节。
- 语言镜像和基础镜像使用次版本标签（如 `golang:1.27-alpine`、`rust:1.100-alpine`、`alpine:3.24`），数据库镜像使用主版本标签（如 `postgres:18-alpine`、`redis:8-alpine`）。
- 生产环境应固定到具体版本和摘要 (digest)，并定期更新以获得安全修复。

## 章节内容导航

* [DevOps 完整工作流](21.1_devops_workflow.md) — 用 GitLab CI 测试、构建和部署
* [GitHub Actions](21.2_github_actions.md) — 构建镜像并推送到 Registry
* [Drone](21.3_drone.md) — 部署 Drone 并运行第一条流水线
* [Drone Demo](21.4_drone_demo.md) — 配套示例文件的用法
* [在 IDE 中使用 Docker](21.5_ide.md) — 用 Compose 运行开发容器
* [VS Code](21.6_vsCode.md) — 配置 Dev Containers
* [实战案例](21.7_practical_examples.md) — Go、Rust、数据库与微服务的 Dockerfile 和 Compose 文件
* [本章小结](summary.md)
