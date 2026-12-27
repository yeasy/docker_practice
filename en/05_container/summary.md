## Summary

This chapter covered starting, stopping, accessing, exporting, and removing containers.

| Operation | Command | Description |
|------|------|------|
| Create and run a container | `docker run` | The most common way to start a container |
| Start interactively | `docker run -it` | For debugging or one-time tasks |
| Run in the background | `docker run -d` | For applications that run as services |
| Restart automatically | `docker run --restart policy` | What to do when the main process exits or Docker restarts |
| Start a stopped container | `docker start` | Reuse an existing container |
| Stop gracefully | `docker stop` | Send the stop signal (SIGTERM by default), then SIGKILL after the timeout |
| Force a stop | `docker kill` | Send SIGKILL immediately by default |
| Restart | `docker restart` | Stop the container and immediately start it again |
| Access a container for debugging | `docker exec -it container_name bash` | If only `sh` is available, use it in place of `bash`. For images without a shell, see [Section 5.4](5.4_attach_exec.md) |
| Run a single command | `docker exec container_name command` | Run without starting an interactive session |
| Attach to the main process | `docker attach container_name` | Use with caution. Exiting may stop the container. |
| Export and import a file system | `docker export`, `docker import` | Excludes volume data and image settings |
| Remove a stopped container | `docker rm container_name` | Stop the container first |
| Force removal of a running container | `docker rm -f container_name` | Send SIGKILL and remove the container |
| Remove a container and its anonymous volumes | `docker rm -v container_name` | Remove anonymous volumes at the same time |
| Remove all stopped containers | `docker container prune` | Remove containers in bulk |

### Further Reading

- [Running in the Background](5.2_daemon.md): Understand the `-d` option and the container lifecycle
- [Accessing a Container](5.4_attach_exec.md): Work inside a running container
- [Network Configuration](../09_network/README.md): Understand how port mapping works
- [Data Management](../08_data/README.md): Explore options for persisting data
- [Removing Images](../04_image/4.3_rm.md): Clean up images
- [Volumes](../08_data/8.1_volume.md): Manage volumes
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
