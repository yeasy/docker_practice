## 本章小结

本章介绍了 Docker Hub 的使用、用 Registry 搭建私有仓库，以及用 Nexus 3 统一管理镜像和软件包。

| 主题 | 要点 |
|------|------|
| **选择镜像** | 优先使用官方镜像 |
| **拉取限制** | 匿名用户每 6 小时 100 次，Personal 账户每 6 小时 200 次 |
| **账户安全** | 启用 2FA，用访问令牌登录，令牌通过标准输入传入 |
| **自动化** | 可以使用 Webhooks；自动构建已弃用，改用 CI 构建并推送镜像 |
| **本机实验** | `registry:3` 默认没有认证和 TLS。启动容器时，应把端口绑定到 `127.0.0.1`，只供本机访问 |
| **多机访问** | 为 Registry 配置 TLS 和 `htpasswd` 认证，客户端信任自建 CA |
| **Nexus 3** | 启用 Docker Bearer Token Realm，按仓库授权，经 NGINX 提供 HTTPS |

### 延伸阅读

- [镜像加速器](../03_install/3.9_mirror.md)：加速下载
- [获取镜像](../04_image/4.1_pull.md)：标签与摘要的用法
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
