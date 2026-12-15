## Chapter Summary

Docker Compose simplifies multi-container application management by letting you define services, networks, and volumes declaratively in a YAML file.

| Concept | Key Points |
|------|------|
| **Core concepts** | Services and projects |
| **Configuration file** | `compose.yaml` (recommended) or `docker-compose.yml` |
| **Version** | Compose V2 is a CLI plugin written in Go. Invoke it with `docker compose`. |
| **Start** | `docker compose up -d` starts all services. |
| **Stop** | `docker compose down` stops and removes containers. |
| **Check status** | `docker compose ps` shows service status. |
| **View logs** | `docker compose logs` displays service logs. |
| **Compose file** | Supports top-level elements such as `services`, `networks`, and `volumes`. |

### Further Reading

- [Compose File](11.5_compose_file.md): Detailed syntax reference
- [Compose Commands](11.4_commands.md): Complete command list
- [Network Configuration](../09_network/README.md): Docker networking fundamentals
- [Data Management](../08_data/README.md): Managing volumes
---

> 📝 **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [pull request](https://github.com/yeasy/docker_practice/pulls).
