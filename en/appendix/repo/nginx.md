## Nginx

### Overview

[Nginx](https://en.wikipedia.org/wiki/Nginx) is a high-performance, open-source web server. It can also act as a reverse proxy, a load balancer, and a mail proxy for SMTP, POP3, and IMAP.

The repository is on the [official Nginx image page on Docker Hub](https://hub.docker.com/_/nginx/). See the tags list on Docker Hub for available versions.

### Usage

The following command starts a static web server and maps port `80` in the container to port `8080` on the host.

```bash
$ docker run --name some-nginx -d -p 8080:80 \
    -v /some/content:/usr/share/nginx/html:ro \
    nginx:1.30-alpine
```
Instead of mounting a directory, you can use a Dockerfile to copy the static pages into the image.

```docker
FROM nginx:1.30-alpine
COPY static-html-directory /usr/share/nginx/html
```
Then build the image and start a container.

```bash
$ docker build -t some-content-nginx:1.0 .
$ docker run --name some-content -d -p 8081:80 some-content-nginx:1.0
```
The default Nginx configuration file is `/etc/nginx/nginx.conf`. To replace it, mount a local configuration file at that path.

```bash
$ docker run --name some-nginx-conf -d -p 8082:80 \
    -v /path/nginx.conf:/etc/nginx/nginx.conf:ro \
    nginx:1.30-alpine
```

### Dockerfile

See the [official Nginx image documentation directory](https://github.com/docker-library/docs/tree/master/nginx).
