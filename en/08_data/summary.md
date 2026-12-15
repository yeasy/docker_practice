## Summary

This chapter covered three ways to manage data in Docker: volumes, bind mounts, and tmpfs mounts.

| Method | Characteristics | Use Cases |
|------|------|---------|
| **Volume** | Managed by Docker, with a lifecycle independent of the container | Databases, application data (recommended for production) |
| **Bind mount** | Mounts a host directory for greater flexibility | Development environments, configuration files, logs |
| **tmpfs mount** | Stores data only in memory. Data disappears when the container stops. | Sensitive temporary data, high-speed caches |

| Operation | Command |
|------|------|
| Create a volume | `docker volume create name` |
| List volumes | `docker volume ls` |
| Inspect a volume | `docker volume inspect name` |
| Remove a volume | `docker volume rm name` |
| Clean up unused volumes | `docker volume prune` |
| Mount a volume | `-v name:/path` or `--mount source=name,target=/path` |

### Further Reading

- [Volumes](8.1_volume.md) covers persistent storage managed by Docker.
- [Bind Mounts](8.2_bind-mounts.md) explains how to mount host directories.
- [tmpfs Mounts](8.3_tmpfs.md) covers temporary storage in memory.
- [Storage Drivers](../12_implementation/12.4_ufs.md) explains how Docker storage works.
- [Data Management in Compose](../11_compose/11.5_compose_file.md) covers mount configuration in Compose.
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
