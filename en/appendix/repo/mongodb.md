## MongoDB

### Overview

[MongoDB](https://en.wikipedia.org/wiki/MongoDB) is an open-source NoSQL database.

The repository is at `https://hub.docker.com/_/mongo/`. See the tags list on Docker Hub for available versions.

### Usage

By default, the database listens on port `27017`.

```bash
$ docker run --name mongo -d mongo
```
To connect another application to the container, first create a network.
```bash
$ docker network create my-mongo-net
```
Then start the MongoDB container.
```bash
$ docker run --name some-mongo -d --network my-mongo-net mongo
```
Finally, start the application container.
```bash
$ docker run --name some-app -d --network my-mongo-net application-that-uses-mongo
```
Alternatively, connect using `mongosh` (MongoDB 6.0 and later no longer include the legacy `mongo` command-line tool).

```bash
$ docker run -it --rm \
    --network my-mongo-net \
    mongo \
    mongosh "some-mongo:27017/test"
```

### Dockerfile

See the [official Mongo image documentation directory](https://github.com/docker-library/docs/tree/master/mongo).
