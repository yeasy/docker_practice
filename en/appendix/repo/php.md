## PHP

### Overview

[PHP](https://en.wikipedia.org/wiki/PHP) (PHP: Hypertext Preprocessor) is a widely used, open-source, general-purpose scripting language. You can embed it in HTML, and it is particularly well suited to web development.

The repository is on the [official PHP image page on Docker Hub](https://hub.docker.com/_/php/). See the tags list on Docker Hub for available versions.

### Usage

The following command runs a PHP script from the current directory.

```bash
$ docker run -it --rm -v "$PWD":/app -w /app php:8.5-alpine php your-script.php
```

To run a web application, use `php:8.5-apache`, which includes Apache, or pair `php:8.5-fpm-alpine` with Nginx.

### Dockerfile

See the [official PHP image documentation directory](https://github.com/docker-library/docs/tree/master/php).
