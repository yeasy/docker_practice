## PHP

### Overview

[PHP](https://en.wikipedia.org/wiki/Php) (Hypertext Preprocessor) is a widely used, open-source, general-purpose scripting language. You can embed it in HTML, and it is particularly well suited to web development.

The repository is on the [official PHP image page on Docker Hub](https://hub.docker.com/_/php/). See the tags list on Docker Hub for available versions.

### Usage

The following command runs an existing PHP script.

```bash
$ docker run -it --rm -v "$PWD":/app -w /app php:alpine php your-script.php
```

### Dockerfile

See the [official PHP image documentation directory](https://github.com/docker-library/docs/tree/master/php).
