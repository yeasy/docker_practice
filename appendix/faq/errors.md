## 常见错误处理

下表中的错误信息以 Docker Engine 29.x 为准，旧版本的措辞可能不同。

| 错误信息 / 现象 | 可能原因 | 解决方案 |
| :--- | :--- | :--- |
| `failed to connect to the docker API at unix:///var/run/docker.sock; check if the path is correct and if the daemon is running`（旧版本为 `Cannot connect to the Docker daemon ...`） | Docker 服务未启动，或当前 context 指向了其他地址 | Linux：`sudo systemctl start docker`<br>macOS/Windows：启动 Docker Desktop<br>用 `docker context ls` 检查当前 context |
| `permission denied while trying to connect to the docker API at unix:///var/run/docker.sock` | 当前用户无权访问 Docker 套接字 | 临时使用 `sudo docker ...`，或确认风险后执行 `sudo usermod -aG docker $USER` 并重新登录。加入 `docker` 用户组等同于获得 root 权限，安全要求较高的环境应优先评估 rootless 模式 |
| `failed to resolve reference "...": ...: not found`，使用经典镜像存储时为 `manifest for ... not found: manifest unknown` | 镜像标签不存在 | 检查标签拼写，并在 Docker Hub 上确认该镜像有此标签 |
| 拉取镜像时出现 `connection refused` | 网络不通或镜像源无法访问 | 检查网络和代理，或配置[镜像加速器](../../03_install/3.9_mirror.md) |
| `Bind for 0.0.0.0:8080 failed: port is already allocated` | 宿主机端口已被其他容器占用 | 用 `docker ps --filter publish=8080` 找到该容器并停止，或换用其他端口（`-p 8081:80`） |
| `failed to bind host port 0.0.0.0:8080/tcp: address already in use` | 宿主机端口已被其他进程占用 | 用 `sudo lsof -i :8080` 找到该进程，确认后停止，或换用其他端口 |
| `exec /app: exec format error` | 镜像架构与宿主机不匹配（如在 x86 上运行 ARM 镜像），或脚本缺少 shebang | 用 `docker image inspect --format '{{.Architecture}}'` 检查镜像架构，拉取或用 `docker buildx` 构建对应架构的镜像；脚本应以 `#!/bin/sh` 等开头 |
| `exec /entrypoint.sh: no such file or directory`，但文件确实存在 | 找不到脚本的解释器或程序依赖的动态链接库 | 检查 shebang 指定的解释器是否存在（Alpine 默认没有 `bash`），脚本是否使用了 Windows 换行符（CRLF），程序是否依赖 Alpine 没有的 glibc |
| `iptables: No chain/target/match by that name` | 防火墙服务重载后清除了 Docker 创建的规则 | 重启 Docker 服务以重建规则：`sudo systemctl restart docker` |
| 容器内无法访问外网 | DNS 配置有误，或宿主机防火墙拦截了转发 | 按[网络连接问题](../debug.md)中的步骤排查 |
