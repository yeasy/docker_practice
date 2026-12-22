# Chapter 2. Core Concepts

> **Version note**: This chapter and its examples are based on Docker v29.x.

Docker builds, distributes, and runs applications through three core concepts.

* **[Image](2.1_image.md)**. A read-only template contains the programs, libraries, resources, and configuration files an application needs. It also specifies runtime settings such as anonymous volumes, environment variables, and the user account. An image contains no dynamic data and remains unchanged after the build.
* **[Container](2.2_container.md)**. An image defines a container much as a class defines an object in object-oriented programming. Each container is an instance of an image. You can create, start, pause, stop, and remove containers.
* **[Repository](2.3_repository.md)**. A repository groups images of the same software and uses tags to distinguish versions. Repositories live in a Docker registry, which stores and distributes images so that other hosts can run them.
