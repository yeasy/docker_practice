## MySQL

### Overview

[MySQL](https://en.wikipedia.org/wiki/MySQL) is an open-source relational database.

The repository is on the [official MySQL image page on Docker Hub](https://hub.docker.com/_/mysql/). See the tags list on Docker Hub for available versions. The `latest` tag points to an Innovation release. If you need long-term maintenance, choose an LTS version such as `8.4`.

### Usage

The first time you start the container, you must use an environment variable to specify how the root password is set. Otherwise, the container exits with an error. Common environment variables include:

* `MYSQL_ROOT_PASSWORD`: Password for the root user. Alternatively, set `MYSQL_RANDOM_ROOT_PASSWORD=yes` to generate a random password and write it to the container log.
* `MYSQL_DATABASE`: Database to create on first startup.
* `MYSQL_USER` and `MYSQL_PASSWORD`: Regular user to create on first startup, and its password. The user has full privileges on the database above.

The database listens on port `3306` and stores its data in `/var/lib/mysql`. First, create a network.
```bash
$ docker network create my-mysql-net
```
Then start the MySQL container with a named volume for its data.
```bash
$ docker run --name some-mysql -d --network my-mysql-net -v mysql-data:/var/lib/mysql -e MYSQL_ROOT_PASSWORD=mysecretpassword mysql:8.4
```
Finally, start the application container. The application connects to the database using the hostname `some-mysql`.
```bash
$ docker run --name some-app -d --network my-mysql-net application-that-uses-mysql
```
You can also connect using the `mysql` command-line client.

```bash
$ docker run -it --rm \
    --network my-mysql-net \
    mysql:8.4 \
    mysql -hsome-mysql -uroot -p
```

### Dockerfile

See the [official MySQL image documentation directory](https://github.com/docker-library/docs/tree/master/mysql).
