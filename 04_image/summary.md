## 本章小结

**镜像由只读层叠加而成，应使用 Dockerfile 构建，并用明确的标签或摘要引用。** 本章的常用命令如下：

| 操作 | 命令 |
|------|------|
| 拉取镜像 | `docker pull 镜像名:标签` |
| 拉取所有标签 | `docker pull -a 镜像名` |
| 指定平台 | `docker pull --platform linux/amd64 镜像名:标签` |
| 用摘要拉取 | `docker pull 镜像名@sha256:...` |
| 列出镜像 | `docker image ls` |
| 使用传统表格视图 | `docker image ls --format table` |
| 按仓库名过滤 | `docker image ls nginx` |
| 列出虚悬镜像 | `docker image ls -f dangling=true` |
| 只输出 ID | `docker image ls -q` |
| 显示摘要 | `docker image ls --digests` |
| 自定义格式 | `docker image ls --format "..."` |
| 查看空间占用 | `docker system df` |
| 删除指定镜像 | `docker rmi 镜像名:标签` |
| 强制删除 | `docker rmi -f 镜像名:标签` |
| 删除虚悬镜像 | `docker image prune` |
| 删除未使用镜像 | `docker image prune -a` |
| 批量删除 | `docker rmi $(docker image ls -q -f ...)` |
| 把容器保存为镜像 | `docker commit 容器名 镜像名:标签` |
| 构建镜像 | `docker build -t 镜像名:标签 .` |
| 从 rootfs 压缩包导入 | `docker import 文件 镜像名:标签` |
| 保存和加载镜像 | `docker save`、`docker load` |

### 延伸阅读

- [镜像加速器](../03_install/3.9_mirror.md)：加速镜像下载
- [Docker Hub](../06_repository/6.1_dockerhub.md)：官方镜像仓库
- [镜像](../02_basic_concept/2.1_image.md)：理解镜像概念
- [Dockerfile 指令详解](../07_dockerfile/README.md)：编写 Dockerfile
- [删除容器](../05_container/5.6_rm.md)：清理容器
- [数据卷](../08_data/8.1_volume.md)：清理数据卷
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
