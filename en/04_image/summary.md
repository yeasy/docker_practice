## Summary

This chapter covered how to pull, list, remove, and build Docker images.

| Operation | Command |
|------|------|
| Pull an image | `docker pull image-name:tag` |
| Pull all tags | `docker pull -a image-name` |
| Specify a platform | `docker pull --platform linux/amd64 image-name` |
| Pull by digest | `docker pull image-name@sha256:...` |
| List all images | `docker images` |
| Filter by repository name | `docker images nginx` |
| List dangling images | `docker images -f dangling=true` |
| Output only IDs | `docker images -q` |
| Show digests | `docker images --digests` |
| Customize the output format | `docker images --format "..."` |
| Check disk usage | `docker system df` |
| Remove a specific image | `docker rmi image-name:tag` |
| Force removal | `docker rmi -f image-name` |
| Remove dangling images | `docker image prune` |
| Remove unused images | `docker image prune -a` |
| Remove images in bulk | `docker rmi $(docker images -q -f ...)` |

### Further Reading

- [Pulling Images](4.1_pull.md) — Pull images from a registry
- [Listing Images](4.2_list.md) — View and filter images
- [Removing Images](4.3_rm.md) — Clean up local images
- [Registry Mirrors](../03_install/3.9_mirror.md) — Speed up image downloads
- [Docker Hub](../06_repository/6.1_dockerhub.md) — Official image repositories
- [Images](../02_basic_concept/2.1_image.md) — Understand the concept of an image
- [Removing Containers](../05_container/5.6_rm.md) — Clean up containers
- [Volumes](../08_data/8.1_volume.md) — Clean up volumes
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
