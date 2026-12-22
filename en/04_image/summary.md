## Summary

**An image is a stack of read-only layers. Build it with a Dockerfile and refer to it by an explicit tag or digest.** The common commands in this chapter are:

| Operation | Command |
|------|------|
| Pull an image | `docker pull image-name:tag` |
| Pull all tags | `docker pull -a image-name` |
| Specify a platform | `docker pull --platform linux/amd64 image-name:tag` |
| Pull by digest | `docker pull image-name@sha256:...` |
| List images | `docker image ls` |
| Use the classic table view | `docker image ls --format table` |
| Filter by repository name | `docker image ls nginx` |
| List dangling images | `docker image ls -f dangling=true` |
| Output only IDs | `docker image ls -q` |
| Show digests | `docker image ls --digests` |
| Customize the output format | `docker image ls --format "..."` |
| Check disk usage | `docker system df` |
| Remove a specific image | `docker rmi image-name:tag` |
| Force removal | `docker rmi -f image-name:tag` |
| Remove dangling images | `docker image prune` |
| Remove unused images | `docker image prune -a` |
| Remove images in bulk | `docker rmi $(docker image ls -q -f ...)` |
| Save a container as an image | `docker commit container-name image-name:tag` |
| Build an image | `docker build -t image-name:tag .` |
| Import a rootfs archive | `docker import file image-name:tag` |
| Save and load an image | `docker save`, `docker load` |

### Further Reading

- [Registry Mirrors](../03_install/3.9_mirror.md) — Speed up image downloads
- [Docker Hub](../06_repository/6.1_dockerhub.md) — Official image repositories
- [Images](../02_basic_concept/2.1_image.md) — Understand the concept of an image
- [Dockerfile Instructions in Detail](../07_dockerfile/README.md) — Write Dockerfiles
- [Removing Containers](../05_container/5.6_rm.md) — Clean up containers
- [Volumes](../08_data/8.1_volume.md) — Clean up volumes
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
