## MongoDB

### Overview

[MongoDB](https://en.wikipedia.org/wiki/MongoDB) is a document-oriented NoSQL database. The Community Edition is released under the [SSPL](https://www.mongodb.com/legal/licensing/community-edition).

The repository is on the [official MongoDB image page on Docker Hub](https://hub.docker.com/_/mongo/). See the tags list on Docker Hub for available versions.

### Usage

The database listens on port `27017` and stores its data in `/data/db`. Authentication is disabled by default. If you set `MONGO_INITDB_ROOT_USERNAME` and `MONGO_INITDB_ROOT_PASSWORD` the first time you start the container, the image creates an administrator and enables authentication.

First, create a network.
```bash
$ docker network create my-mongo-net
```
Then start the MongoDB container.
```bash
$ docker run --name some-mongo -d --network my-mongo-net \
    -v mongo-data:/data/db \
    -e MONGO_INITDB_ROOT_USERNAME=mongoadmin \
    -e MONGO_INITDB_ROOT_PASSWORD=mysecretpassword \
    mongo:8.0
```
Finally, start the application container. The application connects to the database using the hostname `some-mongo`.
```bash
$ docker run --name some-app -d --network my-mongo-net application-that-uses-mongo
```
You can also connect using `mongosh` (MongoDB 6.0 and later no longer include the legacy `mongo` command-line tool).

```bash
$ docker run -it --rm \
    --network my-mongo-net \
    mongo:8.0 \
    mongosh --host some-mongo --authenticationDatabase admin -u mongoadmin -p
```

### Dockerfile

See the [official MongoDB image documentation directory](https://github.com/docker-library/docs/tree/master/mongo).
