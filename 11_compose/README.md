# 第十一章 Docker Compose

Docker Compose 用一个 YAML 文件定义多容器应用，并在单个 Docker 主机上运行它。跨主机集群编排应使用 Swarm、Kubernetes 或云厂商托管服务。

> ⚠️ **Compose V1 已停止支持**
>
> 用 Python 编写的 Compose V1（命令为 `docker-compose`）已于 2023 年中停止支持。现行版本用 Go 编写，是 Docker CLI 的官方插件，命令为 `docker compose`（中间为空格）。本书使用 Compose v5，它与 v2 功能一致。

## Docker Compose 解决什么问题？

假设一个 Web 应用由前端、后端、数据库三个容器组成，启动它们需要处理：

1. **启动顺序**：先启动数据库，再启动后端，最后启动前端
2. **网络连接**：三个容器需要能彼此通信
3. **卷挂载**：本地代码需要挂载到容器内
4. **环境变量**：每个服务的配置需要逐个设置

用 `docker run` 逐个启动，就要维护三条冗长的命令。**Compose 把这些配置记录在一个 YAML 文件中**，团队成员执行 `docker compose up` 即可得到相同的开发或测试环境。

本章先介绍安装、基本用法、命令和模板文件，再以四个 Web 应用为例说明具体配置。

* [简介](11.1_introduction.md)
* [安装与卸载](11.2_install.md)
* [使用](11.3_usage.md)
* [命令说明](11.4_commands.md)
* [Compose 模板文件](11.5_compose_file.md)
* [实战 Django](11.6_django.md)
* [实战 Rails](11.7_rails.md)
* [实战 WordPress](11.8_wordpress.md)
* [实战 LNMP](11.9_lnmp.md)
