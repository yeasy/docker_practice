## CentOS

### Overview

[CentOS](https://en.wikipedia.org/wiki/CentOS) is a popular Linux distribution whose packages largely match those in the Red Hat family of distributions.

> ⚠️ **Important**: CentOS 8 reached end of life (EOL) on December 31, 2021. **All support for CentOS 7 ended** on June 30, 2024. The official CentOS image on Docker Hub **no longer receives updates** and contains unpatched security vulnerabilities.
>
> As of 2026, we **strongly recommend** the following production-grade alternatives for any new project:
> - [Rocky Linux](https://hub.docker.com/r/rockylinux/rockylinux) is a community-driven project started by the original founder of CentOS. Rocky Linux 9 is currently the most widely used version.
> - [AlmaLinux](https://hub.docker.com/_/almalinux) is an enterprise distribution backed by CloudLinux that offers long-term support.
> - [CentOS Stream](https://quay.io/repository/centos/centos) is the upstream development branch of RHEL. Its images have moved to Quay.io. It is suitable for development and testing but is not recommended for production.

The repository is on the [official CentOS image page on Docker Hub](https://hub.docker.com/_/centos). It provides images for CentOS versions 5 through 8 as historical archives only. They no longer receive updates.

### Usage

Use Rocky Linux 9 as a replacement (**recommended**):

```bash
$ docker run --name rocky -it rockylinux/rockylinux:9 bash
```
Use the older CentOS 7 image (**for legacy project maintenance only, not recommended**):

```bash
$ docker run --name centos -it centos:7 bash
```

### Dockerfile

See the [official CentOS image documentation directory](https://hub.docker.com/_/centos).
