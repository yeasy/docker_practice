## Redis

### 基本信息

[Redis](https://en.wikipedia.org/wiki/Redis) 是内存键值数据库。从 8.0 版起，使用者可以在 RSALv2、SSPLv1 和 AGPLv3 三种[许可证](https://redis.io/legal/licenses/)中任选其一。

该仓库位于 [Docker Hub 的 Redis 官方镜像页](https://hub.docker.com/_/redis/)。具体可用版本以 Docker Hub 上的 tags 列表为准。

### 使用方法

数据库监听 `6379` 端口。

以下示例任选一种。[Redis 官方镜像](https://hub.docker.com/_/redis)默认允许无密码连接，因此前两个示例只绑定宿主机回环地址。

```bash
$ docker run --name some-redis -d -p 127.0.0.1:6379:6379 redis:8-alpine
```
需要[持久存储](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/)时，启用 AOF，并把数据目录 `/data` 挂载到命名卷：

```bash
$ docker run --name some-redis -d -p 127.0.0.1:6379:6379 \
    -v redis-data:/data \
    redis:8-alpine redis-server --appendonly yes
```
供其他容器连接时，无须映射端口。首先创建网络：
```bash
$ docker network create my-redis-net
```
然后启动 Redis 容器：
```bash
$ docker run --name some-redis -d --network my-redis-net redis:8-alpine
```
最后启动应用容器，应用以 `some-redis` 为主机名连接数据库：
```bash
$ docker run --name some-app -d --network my-redis-net application-that-uses-redis
```
也可以用 `redis-cli` 连接：

```bash
$ docker run -it --rm \
    --network my-redis-net \
    redis:8-alpine \
    redis-cli -h some-redis
```

### Dockerfile

请到 [Redis 官方镜像文档目录](https://github.com/docker-library/docs/tree/master/redis) 查看。
