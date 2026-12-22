## MySQL

### 基本信息

[MySQL](https://en.wikipedia.org/wiki/MySQL) 是开源的关系数据库。

该仓库位于 [Docker Hub 的 MySQL 官方镜像页](https://hub.docker.com/_/mysql/)。具体可用版本以 Docker Hub 上的 tags 列表为准。`latest` 指向创新版（Innovation），需要长期维护时应选择 `8.4` 等 LTS 版本。

### 使用方法

首次启动时必须通过环境变量指定 root 密码的设置方式，否则容器会报错退出。常用的环境变量包括：

* `MYSQL_ROOT_PASSWORD`：root 用户的密码；也可以改用 `MYSQL_RANDOM_ROOT_PASSWORD=yes` 随机生成密码并写入容器日志
* `MYSQL_DATABASE`：首次启动时创建的数据库
* `MYSQL_USER`、`MYSQL_PASSWORD`：首次启动时创建的普通用户及其密码，该用户拥有上述数据库的全部权限

数据库监听 `3306` 端口，数据保存在 `/var/lib/mysql`。首先创建网络：
```bash
$ docker network create my-mysql-net
```
然后启动 MySQL 容器，并用命名卷保存数据：
```bash
$ docker run --name some-mysql -d --network my-mysql-net -v mysql-data:/var/lib/mysql -e MYSQL_ROOT_PASSWORD=mysecretpassword mysql:8.4
```
最后启动应用容器，应用以 `some-mysql` 为主机名连接数据库：
```bash
$ docker run --name some-app -d --network my-mysql-net application-that-uses-mysql
```
也可以用 `mysql` 命令行客户端连接：

```bash
$ docker run -it --rm \
    --network my-mysql-net \
    mysql:8.4 \
    mysql -hsome-mysql -uroot -p
```

### Dockerfile

请到 [MySQL 官方镜像文档目录](https://github.com/docker-library/docs/tree/master/mysql) 查看。
