## MySQL

### Overview

[MySQL](https://en.wikipedia.org/wiki/MySQL) is an open-source relational database.

The repository is on the [official MySQL image page on Docker Hub](https://hub.docker.com/_/mysql/). See the tags list on Docker Hub for available versions.

### Usage

By default, the database listens on port `3306`.

```bash
$ docker run --name some-mysql -e MYSQL_ROOT_PASSWORD=mysecretpassword -d mysql
```
Other applications can then connect to the container.

First, create a network.
```bash
$ docker network create my-mysql-net
```
Then start the MySQL container.
```bash
$ docker run --name some-mysql -d --network my-mysql-net -e MYSQL_ROOT_PASSWORD=mysecretpassword mysql
```
Finally, start the application container.
```bash
$ docker run --name some-app -d --network my-mysql-net application-that-uses-mysql
```
Alternatively, connect using the `mysql` command-line client.

```bash
$ docker run -it --rm \
    --network my-mysql-net \
    mysql \
    sh -c 'exec mysql -hsome-mysql -P3306 -uroot -p'
```

### Dockerfile

See the [official MySQL image documentation directory](https://github.com/docker-library/docs/tree/master/mysql).
