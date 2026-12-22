## WordPress

### 基本信息

[WordPress](https://en.wikipedia.org/wiki/WordPress) 是开源的博客和内容管理系统，基于 PHP 和 MySQL。

该仓库位于 [Docker Hub 的 WordPress 官方镜像页](https://hub.docker.com/_/wordpress/)。具体可用版本以 Docker Hub 上的 tags 列表为准。

### 使用方法

WordPress 需要连接 MySQL 数据库，容器内的 Web 服务监听 `80` 端口。

首先创建网络：
```bash
$ docker network create my-wordpress-net
```
启动 MySQL 容器，同时创建 WordPress 使用的数据库和用户：
```bash
$ docker run --name some-mysql -d --network my-wordpress-net \
    -v wordpress-db:/var/lib/mysql \
    -e MYSQL_RANDOM_ROOT_PASSWORD=yes \
    -e MYSQL_DATABASE=wordpress \
    -e MYSQL_USER=wordpress \
    -e MYSQL_PASSWORD=mysecretpassword \
    mysql:8.4
```
启动 WordPress 容器，数据库名、用户名和密码必须与上面一致：
```bash
$ docker run --name some-wordpress -d --network my-wordpress-net \
    -p 8080:80 \
    -v wordpress-data:/var/www/html \
    -e WORDPRESS_DB_HOST=some-mysql \
    -e WORDPRESS_DB_USER=wordpress \
    -e WORDPRESS_DB_PASSWORD=mysecretpassword \
    -e WORDPRESS_DB_NAME=wordpress \
    wordpress:7
```
待 MySQL 初始化完成后，访问 `http://localhost:8080` 进入安装页面。

示例中的环境变量含义如下：

* `WORDPRESS_DB_HOST`：MySQL 服务的主机名
* `WORDPRESS_DB_USER`：MySQL 数据库的用户名
* `WORDPRESS_DB_PASSWORD`：MySQL 数据库的密码
* `WORDPRESS_DB_NAME`：WordPress 要使用的数据库名，该数据库必须已经存在，WordPress 容器不会创建它

使用 Compose 部署的方法见[实战 WordPress](../../11_compose/11.8_wordpress.md)。

### Dockerfile

请到 [WordPress 官方镜像文档目录](https://github.com/docker-library/docs/tree/master/wordpress) 查看。
