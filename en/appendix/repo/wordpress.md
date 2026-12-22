## WordPress

### Overview

[WordPress](https://en.wikipedia.org/wiki/WordPress) is an open-source blogging and content management system built on PHP and MySQL.

The repository is on the [official WordPress image page on Docker Hub](https://hub.docker.com/_/wordpress/). See the tags list on Docker Hub for available versions.

### Usage

WordPress needs a MySQL database. Its web server listens on port `80` in the container.

First, create a network.
```bash
$ docker network create my-wordpress-net
```
Start the MySQL container, and create the database and user that WordPress will use.
```bash
$ docker run --name some-mysql -d --network my-wordpress-net \
    -v wordpress-db:/var/lib/mysql \
    -e MYSQL_RANDOM_ROOT_PASSWORD=yes \
    -e MYSQL_DATABASE=wordpress \
    -e MYSQL_USER=wordpress \
    -e MYSQL_PASSWORD=mysecretpassword \
    mysql:8.4
```
Start the WordPress container. The database name, username, and password must match the values above.
```bash
$ docker run --name some-wordpress -d --network my-wordpress-net \
    -p 8080:80 \
    -v wordpress-data:/var/www/html \
    -e WORDPRESS_DB_HOST=some-mysql \
    -e WORDPRESS_DB_USER=wordpress \
    -e WORDPRESS_DB_PASSWORD=mysecretpassword \
    -e WORDPRESS_DB_NAME=wordpress \
    wordpress:7
```
After MySQL finishes initializing, open `http://localhost:8080` to reach the installation page.

The environment variables in the example are:

* `WORDPRESS_DB_HOST`: Hostname of the MySQL service
* `WORDPRESS_DB_USER`: MySQL database username
* `WORDPRESS_DB_PASSWORD`: MySQL database password
* `WORDPRESS_DB_NAME`: Name of the database WordPress will use. The database must already exist because the WordPress container does not create it.

To deploy with Compose, see [Running WordPress](../../11_compose/11.8_wordpress.md).

### Dockerfile

See the [official WordPress image documentation directory](https://github.com/docker-library/docs/tree/master/wordpress).
