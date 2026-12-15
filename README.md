# Docker 从入门到实践

从容器入门，用 Compose 部署多服务应用，再学 Kubernetes 编排。

**[在线阅读](https://baohua.ai/books/docker_practice/)** · [English edition](https://baohua.ai/books/docker_practice/en/) · [GitBook 阅读](https://yeasy.gitbook.io/docker_practice) · [全书目录](https://github.com/yeasy/docker_practice/blob/master/SUMMARY.md) · [中文 PDF 预览版](https://github.com/yeasy/docker_practice/releases/download/preview-pdf/docker_practice.pdf) · [英文 PDF 预览版](https://github.com/yeasy/docker_practice/releases/download/preview-pdf/docker_practice-en.pdf) · [进阶阅读](#jin-jie-yue-du)

## 从哪里开始

- **[第一次用 Docker](01_introduction/1.1_quickstart.md)** · 安装 Docker，构建镜像并运行第一个容器。
- **[想部署多服务应用](11_compose/11.3_usage.md)** · 用 Compose 同时启动 Flask 和 Redis。
- **[想学容器编排](13_kubernetes_concepts/13.5_practice.md)** · 用 kind 搭建集群，部署 Nginx 并观察滚动更新。

按阶段学习、练习与自测，见[附录八 · Docker 学习路线图与知识体系](https://yeasy.gitbook.io/docker_practice/fu-lu/appendix/learning_roadmap)。

## 关于本书

本书适合具备基础 Linux 知识的初学者，也可作为容器开发和运维的参考。书中示例以 [Docker Engine v29.x](https://docs.docker.com/engine/release-notes/29/) 为基础。

<img src="_images/open-source-cover.jpg" width="150" alt="《Docker 从入门到实践》开源版封面">

<a name="zheng-shi-chu-ban"></a>
<a name="jin-jie-yue-du"></a>

## 进阶阅读

**《Docker 技术入门与实战》第 4 版**

正式出版，部分主题有更深入的讲解。

[京东图书](https://item.jd.com/15245456.html) · [豆瓣电子书](https://read.douban.com/ebook/685863553/) · [机械工业出版社](https://ebooks.cmpbook.com/detail?id=28975)

<img src="_images/docker_primer4.jpg" width="165" alt="《Docker 技术入门与实战》第 4 版封面">

<details>

<summary>按角色选读</summary>

| 读者角色 | 学习重点 | 核心成果 |
|---------|---------|---------|
| **运维新手** | 第 1-6 章 | 掌握容器的基本概念与操作 |
| **开发者** | 第 1-8 章 → 第 11 章 | 学会容器化应用的构建与部署 |
| **DevOps 工程师** | 第 1-11 章 → 第 13-14 章 → 第 18-21 章 | 实现容器编排与自动化部署流程 |
| **架构师** | 第 1-6 章 → 第 12-17 章 → 第 18-19 章 | 设计高可用、高性能的容器基础设施 |

</details>

## 全书结构

- **入门篇（第 1–6 章）** · 从[第一章](https://yeasy.gitbook.io/docker_practice/di-yi-bu-fen-ru-men-pian/01_introduction)开始，学习镜像、容器和仓库的概念与操作。
- **进阶篇（第 7–11 章）** · 从[第七章 Dockerfile 指令详解](https://yeasy.gitbook.io/docker_practice/di-er-bu-fen-jin-jie-pian/07_dockerfile)开始，学习镜像定制、数据与网络管理、Buildx 和 Compose。
- **深入篇（第 12–17 章）** · 从[底层实现](https://yeasy.gitbook.io/docker_practice/di-san-bu-fen-shen-ru-pian/12_implementation)开始，了解 Kubernetes、Etcd、容器云服务和 Podman 等生态项目。
- **实战篇（第 18–21 章）** · 从[容器安全](https://yeasy.gitbook.io/docker_practice/di-si-bu-fen-shi-zhan-pian/18_security)开始，学习安全防护、监控与日志，以及操作系统和 CI/CD 案例。

## 延伸阅读

- [《前线部署工程实践指南》](https://yeasy.gitbook.io/forward_deployed_engineering_guide/) · 将容器、Kubernetes、GitOps、IaC、供应链、安全、观测与 SLO 组合成可交付、可审计、可运营的部署工程体系。

<details>

<summary>更多系列图书</summary>

- [《智能体 Harness 工程指南》](https://yeasy.gitbook.io/harness_engineering_guide) · Agent 基础设施中的容器化部署与隔离。
- [《大模型安全权威指南》](https://yeasy.gitbook.io/ai_security_guide) · 容器安全与 AI 系统安全的交叉实践。
- [《区块链技术指南》](https://yeasy.gitbook.io/blockchain_guide) · 区块链节点的容器化部署。

</details>

## 反馈与贡献

欢迎在 [GitHub Issues](https://github.com/yeasy/docker_practice/issues/new/choose) 报告勘误或提出建议，也欢迎[参与项目维护](CONTRIBUTING.md)。

[修订记录](CHANGELOG.md) · [贡献者名单](https://github.com/yeasy/docker_practice/graphs/contributors)

<details>

<summary>本地阅读与 PDF 预览版</summary>

在仓库根目录运行以下命令，打开 [本地预览](http://127.0.0.1:9000/) 即可阅读。保存书稿后，页面会自动刷新。

```bash
docker compose up -d --wait
```

默认从 [GitHub 容器仓库](https://github.com/yeasy/mdpress/pkgs/container/mdpress) 拉取最新稳定版 mdPress 镜像（`ghcr.io/yeasy/mdpress:latest`）。镜像已缓存时，可用 `docker compose up -d --wait --pull never` 离线启动。阅读结束后运行 `docker compose down`。

也可以在 macOS 上直接安装 mdPress，使用同一个预览地址。中英文切换已用 mdPress 0.23.1 的 `mdpress serve` 验证，Homebrew 同版本的命令为 `mdpress-cli serve`。

```bash
brew install --cask yeasy/tap/mdpress-cli
mdpress-cli serve
```

中英文 PDF 预览版随主分支更新。[正式版下载](https://github.com/yeasy/docker_practice/releases/latest)。

</details>

<details>

<summary>支持项目</summary>

欢迎鼓励项目一杯 coffee~

<p align="center">
<img width="200" src="_images/donate.jpeg" alt="项目赞赏二维码">
</p>

</details>

<details>

<summary>Star History</summary>

<p align="center">
  <a href="https://star-history.com/#yeasy/docker_practice&Date">
    <img src="https://api.star-history.com/svg?repos=yeasy/docker_practice&type=Date" alt="Star History Chart">
  </a>
</p>

</details>

## 许可证

本书采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可证。

您可以自由分享和演绎，但需署名、非商业使用、相同方式共享。
