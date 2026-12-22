## Ubuntu

### Overview

[Ubuntu](https://en.wikipedia.org/wiki/Ubuntu) is a popular Linux distribution with a long-term support (LTS) release every two years.

The repository is on the [official Ubuntu image page on Docker Hub](https://hub.docker.com/_/ubuntu/). See the tags list on Docker Hub for available versions. The `latest` tag points to the most recent LTS release.

### Usage

By default, the image starts a minimal Ubuntu environment.

```bash
$ docker run --name some-ubuntu -it ubuntu:24.04
root@523c70904d54:/#
```

### Dockerfile

See the [official Ubuntu image documentation directory](https://github.com/docker-library/docs/tree/master/ubuntu).
