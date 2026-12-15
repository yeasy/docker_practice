# Chapter 20 Practical Examples - Operating Systems

## Chapter Overview

This chapter shows how to use Docker with different operating system images. Choosing the right base image is essential when building containerized applications. Operating system images vary in size, features, and performance, making them suitable for different use cases. Through practical examples, this chapter explains in detail how to use popular operating system images in Docker, from lightweight images (BusyBox and Alpine) to full-featured images (Debian, Ubuntu, CentOS, and others).

## Version Guidelines

The operating system images in this chapter's examples follow these versioning guidelines:

- Use major or minor version tags for operating system images such as **Alpine, Debian, Ubuntu, and CentOS** (for example, `alpine:3.21` and `ubuntu:26.04`). Avoid the `latest` tag to keep builds reproducible.
- **Keep the OS major version fixed** while allowing updates to pick up the latest security patches and bug fixes.
- In production, choose a version that meets your needs and update it regularly to receive security fixes.

## Why Choosing the Right Operating System Image Matters

When developing containerized applications, your choice of base operating system image directly affects container size, startup time, security, and runtime performance. Images differ in the features they provide and the resources they consume:

- **Lightweight images** (BusyBox, Alpine) - Only a few MB in size, these images start quickly and work well for microservices, IoT devices, and resource-constrained environments. BusyBox is the smallest option and bundles common Unix utilities. Alpine includes a full-featured package manager that makes it easy to install additional tools.
- **General-purpose images** (Debian, Ubuntu) - These images provide a full Linux feature set and access to a large software ecosystem. They typically range from 80 to 300 MB. They suit applications that need the flexibility to install a variety of dependencies and tools.
- **Enterprise images** (CentOS, Fedora) - Based on the Red Hat ecosystem, these images are widely used in enterprise environments and complex systems. They provide the yum package manager and powerful system administration tools.

The guiding principle is to choose the smallest image that meets your application's needs. This reduces the attack surface, speeds up image pulls and pushes, lowers storage costs, and makes containers easier to distribute and deploy.

## Comparison of Common Operating System Images

| Image | Size | Package Manager | Use Cases | Advantages |
|------|------|--------|--------|------|
| **BusyBox** | ~1 MB | None | Minimal toolsets, initrd | Extremely lightweight, starts in seconds |
| **Alpine** | ~5 MB | apk | Microservices, static applications | Small footprint, includes a package manager |
| **Debian** | ~100 MB | apt-get | General-purpose applications, development environments | Extensive package selection, high stability |
| **Ubuntu** | ~80 MB | apt-get | Use cases similar to Debian's, modern systems | Frequent updates, large user base |
| **CentOS** | ~200 MB | yum | Enterprise applications, compatibility requirements | Enterprise support, high stability |
| **Fedora** | ~200 MB | dnf | Applications that need new features, development environments | Up-to-date software stack, early adoption of new technologies |

## Learning Objectives

By the end of this chapter, you will be able to:

- Describe the characteristics, sizes, and use cases of different operating system images.
- Apply best practices for using various operating system images in Docker.
- Optimize images by choosing a base image that meets your needs.
- Install, configure, and manage applications in containers running different operating systems.
- Use advanced techniques such as multi-stage builds to minimize the final image size.
- Use Docker Compose to orchestrate environments with containers running multiple operating systems.

## Chapter Contents

* [BusyBox](20.1_busybox.md) — An ultralight image with a collection of utilities for embedded systems and minimal containers
* [Alpine](20.2_alpine.md) — A lightweight Linux image widely used for microservices in production
* [Debian and Ubuntu](20.3_debian.md) — Full-featured, general-purpose Linux images with extensive software ecosystems
* [CentOS and Fedora](20.4_centos.md) — Enterprise Linux images for complex systems
* [Chapter Summary](summary.md)
