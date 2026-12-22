# Chapter 20. Working with Operating System Images

Operating system images mostly serve as base images. The one you choose determines which packages are available, how large your image is, and how long it receives security updates. This chapter covers the BusyBox, Alpine, Debian, Ubuntu, CentOS, and Fedora images and lists replacements for CentOS Linux, which is no longer maintained.

## Version Guidelines

- The examples use major or minor version tags, such as `alpine:3.24` and `ubuntu:26.04`. They avoid `latest` because it moves to a different operating system version with each new release.
- Even under a fixed tag, the image changes as security updates arrive. In production, pin a specific version and its digest, and update them regularly.

## Comparison of Common Operating System Images

Sizes are the compressed download sizes of the linux/amd64 images as listed on Docker Hub. Images take up more disk space once unpacked.

| Image | Compressed size | C library | Package manager | Use cases |
|------|------|------|--------|------|
| `busybox:1.38` | 2.2 MB | glibc | None | Quick debugging, running statically linked programs |
| `alpine:3.24` | 3.9 MB | musl | `apk` | Size-sensitive applications whose dependencies support musl |
| `debian:13-slim` | 29.9 MB | glibc | `apt` | General-purpose applications |
| `ubuntu:26.04` | 42.2 MB | glibc | `apt` | General-purpose applications that need a long maintenance period |
| `almalinux:10` | 69.4 MB | glibc | `dnf` | Applications that must be compatible with RHEL |
| `fedora:45` | 71.9 MB | glibc | `dnf` | Development and testing with newer software versions |

Start with your dependencies. If your application or anything it depends on ships only as glibc binaries, do not choose Alpine. Among the images that meet your requirements, prefer one with fewer preinstalled packages: it downloads faster and has fewer vulnerabilities to patch. Finally, check the maintenance period and upgrade before the base image reaches end of life.

## Chapter Contents

* [BusyBox](20.1_busybox.md) — A compact toolkit of common commands
* [Alpine](20.2_alpine.md) — A lightweight distribution based on musl libc
* [Debian and Ubuntu](20.3_debian.md) — General-purpose distributions that use glibc and `apt`
* [CentOS and Fedora](20.4_centos.md) — RHEL-family distributions and replacements for CentOS Linux
* [Summary](summary.md)
