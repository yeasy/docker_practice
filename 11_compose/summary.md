## 本章小结

**Docker Compose 用一个 YAML 文件定义多容器应用的服务、网络和数据卷，并用一组命令管理整个项目。**

| 概念 | 要点 |
|------|------|
| **服务与项目** | 服务 (service) 对应一组相同配置的容器，项目 (project) 由一组关联的服务组成 |
| **版本** | Compose 是 Docker CLI 插件，通过 `docker compose` 使用 |
| **模板文件** | 推荐命名为 `compose.yaml`，用 `docker compose config -q` 校验 |
| **启动与更新** | `docker compose up -d` 启动项目，配置或镜像变化时重建容器 |
| **状态与日志** | `docker compose ps` 和 `docker compose logs` |
| **停止与清理** | `docker compose down` 移除容器和网络，默认保留命名卷 |
| **启动顺序** | `depends_on` 简写只保证启动顺序；等待就绪需配合 `healthcheck` 和 `service_healthy` |
| **敏感信息** | 不写入 Compose 文件；用变量插值引用 `.env`，或用 `secrets` 挂载为文件 |
| **实战示例** | Django、Rails 和 WordPress 均由应用与数据库两个服务组成；LNMP 参考开源项目 |

### 延伸阅读

- [Compose 模板文件](11.5_compose_file.md)：各配置项的用法
- [Compose 命令说明](11.4_commands.md)：常用命令与选项
- [网络配置](../09_network/README.md)：Docker 网络基础
- [数据管理](../08_data/README.md)：数据卷管理
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
