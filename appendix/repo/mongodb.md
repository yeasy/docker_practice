## MongoDB

### 基本信息

[MongoDB](https://en.wikipedia.org/wiki/MongoDB) 是文档型 NoSQL 数据库，社区版采用 [SSPL 许可证](https://www.mongodb.com/legal/licensing/community-edition)发布。

该仓库位于 [Docker Hub 的 MongoDB 官方镜像页](https://hub.docker.com/_/mongo/)。具体可用版本以 Docker Hub 上的 tags 列表为准。

### 使用方法

数据库监听 `27017` 端口，数据保存在 `/data/db`。镜像默认不启用身份验证，首次启动时设置 `MONGO_INITDB_ROOT_USERNAME` 和 `MONGO_INITDB_ROOT_PASSWORD` 后，会创建管理员用户并启用验证。

首先创建网络：
```bash
$ docker network create my-mongo-net
```
然后启动 MongoDB 容器：
```bash
$ docker run --name some-mongo -d --network my-mongo-net \
    -v mongo-data:/data/db \
    -e MONGO_INITDB_ROOT_USERNAME=mongoadmin \
    -e MONGO_INITDB_ROOT_PASSWORD=mysecretpassword \
    mongo:8.0
```
最后启动应用容器，应用以 `some-mongo` 为主机名连接数据库：
```bash
$ docker run --name some-app -d --network my-mongo-net application-that-uses-mongo
```
也可以用 `mongosh` 连接（MongoDB 6.0 起已移除旧版 `mongo` 命令行工具）：

```bash
$ docker run -it --rm \
    --network my-mongo-net \
    mongo:8.0 \
    mongosh --host some-mongo --authenticationDatabase admin -u mongoadmin -p
```

### Dockerfile

请到 [MongoDB 官方镜像文档目录](https://github.com/docker-library/docs/tree/master/mongo) 查看。
