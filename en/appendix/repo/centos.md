## CentOS

### Overview

[CentOS](https://en.wikipedia.org/wiki/CentOS) was a popular Linux distribution rebuilt from the source code of Red Hat Enterprise Linux (RHEL).

> ⚠️ **Important**: CentOS 8 reached end of life (EOL) on December 31, 2021, and CentOS 7 on June 30, 2024. The official CentOS image on Docker Hub no longer receives updates, so known vulnerabilities will not be fixed.
>
> Use one of these distributions for new projects:
> - [Rocky Linux](https://hub.docker.com/r/rockylinux/rockylinux) is a community project started by one of the founders of CentOS. It is compatible with RHEL.
> - [AlmaLinux](https://hub.docker.com/_/almalinux) is governed by the AlmaLinux OS Foundation and sponsored by CloudLinux and other companies. It is compatible with RHEL.
> - [CentOS Stream](https://quay.io/repository/centos/centos) is the upstream development branch of RHEL. Its images are published on Quay.io. Use it to test compatibility with the next RHEL minor release, not to run production workloads.

The old images, CentOS 5 through 8, remain on the [official CentOS image page on Docker Hub](https://hub.docker.com/_/centos) as a historical archive.

### Usage

Rocky Linux and AlmaLinux both maintain major versions 8, 9, and 10. To start Rocky Linux 9, run:

```bash
$ docker run --name rocky -it rockylinux/rockylinux:9 bash
```
If you must maintain a legacy project that depends on CentOS 7, you can still start the old image:

```bash
$ docker run --name centos -it centos:7 bash
```

### Dockerfile

See the [official CentOS image page](https://hub.docker.com/_/centos).
