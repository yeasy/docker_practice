## Nginx

### 基本信息

[Nginx](https://en.wikipedia.org/wiki/Nginx) 是开源的高性能 Web 服务器，也可用作反向代理、负载均衡器，以及 SMTP、POP3、IMAP 邮件代理。

该仓库位于 [Docker Hub 的 Nginx 官方镜像页](https://hub.docker.com/_/nginx/)。具体可用版本以 Docker Hub 上的 tags 列表为准。

### 使用方法

下面的命令启动一个静态页面服务器，并把容器的 `80` 端口映射到本地的 `8080` 端口。

```bash
$ docker run --name some-nginx -d -p 8080:80 \
    -v /some/content:/usr/share/nginx/html:ro \
    nginx:1.30-alpine
```
也可以不挂载目录，而是用 Dockerfile 把静态页面复制到镜像中：

```docker
FROM nginx:1.30-alpine
COPY static-html-directory /usr/share/nginx/html
```
然后构建镜像并启动容器。

```bash
$ docker build -t some-content-nginx:1.0 .
$ docker run --name some-content -d -p 8081:80 some-content-nginx:1.0
```
Nginx 的默认配置文件路径为 `/etc/nginx/nginx.conf`，可以挂载本地的配置文件来替换它：

```bash
$ docker run --name some-nginx-conf -d -p 8082:80 \
    -v /path/nginx.conf:/etc/nginx/nginx.conf:ro \
    nginx:1.30-alpine
```

### Dockerfile

请到 [Nginx 官方镜像文档目录](https://github.com/docker-library/docs/tree/master/nginx) 查看。
