# Chapter 8. Managing Data

A container’s writable layer is deleted with the container. Data that must persist, be shared between containers, or stay off disk belongs in a mount outside that layer. Docker offers three common types of mounts, which differ in where the data is kept (Figure 8-1).

<p align="center">
  <img src="./_images/types-of-mounts.svg" alt="A bind mount keeps data at any path on the host, a volume in a directory managed by Docker, and tmpfs in host memory. Paths without a mount go to the container’s writable layer">
</p>

Figure 8-1. Bind mounts use host paths, volumes use Docker-managed storage, and tmpfs mounts use memory.

* [Volumes](8.1_volume.md)
* [Bind Mounts](8.2_bind-mounts.md)
* [tmpfs Mounts](8.3_tmpfs.md)
