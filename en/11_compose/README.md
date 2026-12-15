# Chapter 11 Docker Compose

Docker Compose defines and runs applications with multiple containers on a single host. To coordinate containers across hosts, use Swarm, Kubernetes, or a managed cloud service.

> ⚠️ **Important: Compose V1 Is No Longer Supported**
>
> Official support for the original Python-based Compose V1 (`docker-compose`) ended in mid-2023. The Go-based Compose V2 has fully replaced it. V2 is available as an official Docker CLI plugin and uses the command `docker compose`, with a space between the words. This book strongly recommends V2 and uses it throughout the following chapters.

## What Problems Does Docker Compose Solve?

Consider a web application with separate containers for the frontend, backend, and database. Its configuration must cover four things.

1. **Startup order**: You need to start the database first, then the backend, and finally the frontend.
2. **Networking**: All three containers need to communicate with one another.
3. **Volume mounts**: You need to mount your local code inside the containers.
4. **Environment variables**: You need to configure each service individually.

Starting these containers separately with `docker run` requires three commands. **Compose records the configuration in one YAML file.** Anyone on the team can reproduce the development or test environment with `docker compose up`.

This chapter covers installation and common Compose tasks, followed by examples for four web application stacks.

* [Introduction](11.1_introduction.md)
* [Installing and Uninstalling Compose](11.2_install.md)
* [Using Compose](11.3_usage.md)
* [Command Reference](11.4_commands.md)
* [The Compose File](11.5_compose_file.md)
* [Hands-On with Django](11.6_django.md)
* [Hands-On with Rails](11.7_rails.md)
* [Hands-On with WordPress](11.8_wordpress.md)
* [Hands-On with LNMP](11.9_lnmp.md)
