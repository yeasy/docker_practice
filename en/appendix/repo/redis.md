## Redis

### Overview

[Redis](https://en.wikipedia.org/wiki/Redis) is an in-memory key-value database. Starting with version 8.0, you can choose any of three [licenses](https://redis.io/legal/licenses/): RSALv2, SSPLv1, or AGPLv3.

The repository is on the [official Redis image page on Docker Hub](https://hub.docker.com/_/redis/). See the tags list on Docker Hub for available versions.

### Usage

The database listens on port `6379`.

The following examples are alternatives. The first two bind only to the host’s loopback address because the [official Redis image](https://hub.docker.com/_/redis) accepts connections without a password by default.

```bash
$ docker run --name some-redis -d -p 127.0.0.1:6379:6379 redis:8-alpine
```
If you need [persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/), enable AOF and mount a named volume at the data directory, `/data`.

```bash
$ docker run --name some-redis -d -p 127.0.0.1:6379:6379 \
    -v redis-data:/data \
    redis:8-alpine redis-server --appendonly yes
```
You do not need to publish the port for other containers to connect. First, create a network.
```bash
$ docker network create my-redis-net
```
Then start the Redis container.
```bash
$ docker run --name some-redis -d --network my-redis-net redis:8-alpine
```
Finally, start the application container. The application connects to the database using the hostname `some-redis`.
```bash
$ docker run --name some-app -d --network my-redis-net application-that-uses-redis
```
You can also connect using `redis-cli`.

```bash
$ docker run -it --rm \
    --network my-redis-net \
    redis:8-alpine \
    redis-cli -h some-redis
```

### Dockerfile

See the [official Redis image documentation directory](https://github.com/docker-library/docs/tree/master/redis).
