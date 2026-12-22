## 本章小结

**流水线只构建一次镜像，各环境部署同一个镜像。**

* 用 commit hash 标识镜像版本，便于追溯；各环境的配置放在镜像之外。
* 第三方 action 固定到完整 commit SHA，流水线默认只授予读权限，密钥由平台的 Secret 注入。
* 能够访问 Docker socket 或以特权模式运行的 runner 可以控制宿主机，只应运行可信代码。
* 用 Compose 或 Dev Containers 运行开发容器，可以统一团队的工具链和系统依赖。
* 多阶段构建让 Go、Rust 应用的最终镜像只包含运行所需的文件；数据库镜像要配置数据卷、初始化脚本和健康检查。
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
