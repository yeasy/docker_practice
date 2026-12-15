## Nginx

### Overview

[Nginx](https://en.wikipedia.org/wiki/Nginx) is a high-performance, open-source web server that supports HTTP, HTTPS, SMTP, POP3, IMAP, and other protocols.

The repository is on the [official Nginx image page on Docker Hub](https://hub.docker.com/_/nginx/). See the tags list on Docker Hub for available versions.

### Usage

The following command starts Nginx as a static web server.

```bash
$ docker run --name some-nginx -v /some/content:/usr/share/nginx/html:ro -d nginx
```
Alternatively, you can use a Dockerfile to copy the static pages directly into the image without a bind mount.

```docker
FROM nginx
COPY static-html-directory /usr/share/nginx/html
```
Then build the new image and start a container.

```bash
$ docker build -t some-content-nginx .
$ docker run --name some-nginx -d some-content-nginx
```
To publish the container port on host port `8080`, run the following command:

```bash
$ docker run --name some-nginx -d -p 8080:80 some-content-nginx
```
The default Nginx configuration file is `/etc/nginx/nginx.conf`. To use a local configuration file, mount it at that path.

```bash
$ docker run -d \
    --name some-nginx \
    -p 8080:80 \
    -v /path/nginx.conf:/etc/nginx/nginx.conf:ro \
    nginx
```

### Dockerfile

See the [official Nginx image documentation directory](https://github.com/docker-library/docs/tree/master/nginx).
