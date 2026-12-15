## WordPress

### Overview

[WordPress](https://en.wikipedia.org/wiki/WordPress) is an open-source blogging and content management framework built on PHP and MySQL.

The repository is at `https://hub.docker.com/_/wordpress/`. See the tags list on Docker Hub for available versions.

### Usage

The WordPress container requires MySQL and listens on port `80` by default.

First, create a network.
```bash
$ docker network create my-wordpress-net
```
Start the MySQL container.
```bash
$ docker run --name some-mysql -d --network my-wordpress-net -e MYSQL_ROOT_PASSWORD=mysecretpassword mysql
```
Start the WordPress container.
```bash
$ docker run --name some-wordpress -d --network my-wordpress-net -e WORDPRESS_DB_HOST=some-mysql -e WORDPRESS_DB_PASSWORD=mysecretpassword wordpress
```
You can set the following environment variables, among others, when starting the WordPress container:

* `WORDPRESS_DB_HOST`: Hostname of the MySQL service
* `WORDPRESS_DB_USER`: MySQL database username
* `WORDPRESS_DB_PASSWORD`: MySQL database password
* `WORDPRESS_DB_NAME`: Name of the database WordPress will use


### Dockerfile

See the [official WordPress image documentation directory](https://github.com/docker-library/docs/tree/master/wordpress).
