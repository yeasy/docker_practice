## Redis

### Overview

[Redis](https://en.wikipedia.org/wiki/Redis) is an open-source, in-memory key-value database.

The repository is on the [Redis Official Image page on Docker Hub](https://hub.docker.com/_/redis/). See the list of tags on Docker Hub for available versions.

### Usage

By default, the database listens on port `6379`.

The following examples are alternatives. The first two bind only to the host’s loopback address because the [official Redis image](https://hub.docker.com/_/redis) accepts connections without a password by default.

```bash
$ docker run --name some-redis -d -p 127.0.0.1:6379:6379 redis
```
You can also enable [persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/).

```bash
$ docker run --name some-redis -d -p 127.0.0.1:6379:6379 redis redis-server --appendonly yes
```
The default data storage location is `/data`. Use `--volumes-from some-volume-container` or `-v /docker/host/dir:/data` to store data locally.

To connect another application to the container, first create a network.
```bash
$ docker network create my-redis-net
```
Then start the Redis container.
```bash
$ docker run --name some-redis -d --network my-redis-net redis
```
Finally, start the application container.
```bash
$ docker run --name some-app -d --network my-redis-net application-that-uses-redis
```
Alternatively, connect using `redis-cli`.

```bash
$ docker run -it --rm \
    --network my-redis-net \
    redis \
    sh -c 'exec redis-cli -h some-redis'
```

### Dockerfile

See the [Redis Official Image documentation directory](https://github.com/docker-library/docs/tree/master/redis).
