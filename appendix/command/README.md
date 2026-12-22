# 附录三：Docker 命令查询

## 基本语法

Docker 命令分为客户端命令和服务端命令两类。前者是日常使用的操作接口，后者用来启动 Docker 守护进程。

* 客户端命令：基本格式为 `docker [OPTIONS] COMMAND [arg...]`；

* 服务端命令：基本格式为 `dockerd [OPTIONS]`。

可以通过 `docker --help` 和 `dockerd --help` 查看本机版本支持的命令和选项。

接下来的两节分别介绍这两个命令。
