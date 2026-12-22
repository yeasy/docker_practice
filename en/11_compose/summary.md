## Summary

**Docker Compose defines the services, networks, and volumes of a multi-container application in one YAML file and manages the whole project with one set of commands.**

| Concept | Key Points |
|------|------|
| **Services and projects** | A service is a set of containers with the same configuration. A project is a group of related services |
| **Version** | Compose is a Docker CLI plugin that you run as `docker compose` |
| **Compose file** | `compose.yaml` is the recommended name. Validate it with `docker compose config -q` |
| **Start and update** | `docker compose up -d` starts the project and recreates containers when their configuration or image changes |
| **Status and logs** | `docker compose ps` and `docker compose logs` |
| **Stop and clean up** | `docker compose down` removes containers and networks but keeps named volumes by default |
| **Startup order** | The short form of `depends_on` controls only the start order. To wait until a service is ready, use `healthcheck` with `service_healthy` |
| **Sensitive data** | Keep it out of the Compose file. Reference `.env` through variable interpolation, or mount it as files with `secrets` |
| **Hands-on examples** | Django, Rails, and WordPress each combine an application service with a database service. LNMP refers to an open source project |

### Further Reading

- [The Compose File](11.5_compose_file.md): How to use each setting
- [Compose Commands](11.4_commands.md): Common commands and options
- [Network Configuration](../09_network/README.md): Docker networking fundamentals
- [Data Management](../08_data/README.md): Managing volumes
---

> 📝 **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [pull request](https://github.com/yeasy/docker_practice/pulls).
