# Chapter 2. Core Concepts

> **Version note**: This chapter and its examples are based on Docker v29.x. For examples that use image tags, check the official documentation for the latest available versions.

Docker relies on three core concepts.

* **Image**. A read-only template contains the programs, libraries, resources, and configuration files an application needs. It also specifies runtime settings such as anonymous volumes, environment variables, and the user account. An image contains no dynamic data and remains unchanged after the build.
* **Container**. An image defines a container much as a class defines an object in object-oriented programming. Each container is an instance of an image. You can create, start, pause, stop, and remove containers.
* **Repository**. A repository groups related images in a registry. A Docker registry stores and distributes images so that other hosts can run an image built locally.

Together, these concepts describe how Docker builds, distributes, and runs applications.

* [Docker Images](2.1_image.md)
* [Docker Containers](2.2_container.md)
* [Docker Repositories](2.3_repository.md)
