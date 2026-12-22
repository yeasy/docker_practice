# Chapter 11. Docker Compose

Docker Compose defines a multi-container application in a YAML file and runs it on a single Docker host. To coordinate containers across hosts, use Swarm, Kubernetes, or a managed cloud service.

> ⚠️ **Compose V1 Is No Longer Supported**
>
> Official support for the Python-based Compose V1 (`docker-compose`) ended in mid-2023. The current version is written in Go, comes as an official Docker CLI plugin, and uses the command `docker compose`, with a space between the words. This book uses Compose v5, which is functionally identical to v2.

## What Problems Does Docker Compose Solve?

Consider a web application with separate containers for the frontend, backend, and database. Its configuration must cover four things.

1. **Startup order**: The database starts first, then the backend, and finally the frontend.
2. **Networking**: All three containers need to communicate with one another.
3. **Volume mounts**: Local code must be mounted inside the containers.
4. **Environment variables**: Each service needs its own settings.

Starting these containers separately with `docker run` means maintaining three long commands. **Compose records the configuration in one YAML file.** Anyone on the team can reproduce the development or test environment with `docker compose up`.

This chapter covers installation, basic usage, commands, and the Compose file, followed by examples for four web application stacks.

* [Introduction](11.1_introduction.md)
* [Installing and Uninstalling Compose](11.2_install.md)
* [Using Compose](11.3_usage.md)
* [Command Reference](11.4_commands.md)
* [The Compose File](11.5_compose_file.md)
* [Running Django](11.6_django.md)
* [Running Rails](11.7_rails.md)
* [Hands-On with WordPress](11.8_wordpress.md)
* [Hands-On with LNMP](11.9_lnmp.md)
