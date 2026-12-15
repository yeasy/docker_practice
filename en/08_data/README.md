# Chapter 8. Managing Data

Docker offers three common ways to mount data in containers (Figure 8-1).

<p align="center">
  <img src="./_images/types-of-mounts.png" alt="Types of Docker data mounts">
</p>

Figure 8-1. Bind mounts use host paths, volumes use Docker-managed storage, and tmpfs mounts use memory.

Choose a mount based on where the data should reside and whether containers need to share it.

* [Volumes](8.1_volume.md)
* [Bind Mounts](8.2_bind-mounts.md)
* [tmpfs Mounts](8.3_tmpfs.md)
