# Chapter 5. Managing Containers

A container isolates one or more applications and their runtime environment. A virtual machine runs applications within a complete guest operating system.

This chapter shows how to create, start, stop, access, export, and remove containers.

## A Note on Version Numbers

The image tags in this chapter follow these conventions.

- Official images use a major or minor version tag, such as `ubuntu:24.04` or `mysql:8.4`. The examples avoid `latest` so that image updates do not change their results.
- Custom images carry an explicit version tag, such as `myapp:v1.0.0`.
- Production deployments should pin an exact version, such as `nginx:1.30.9` or `mysql:8.4.13`, together with the image digest. Each deployment is then reproducible, and upgrades happen only when you choose.

For base images in Dockerfiles, [Chapter 7](../07_dockerfile/README.md) uses major or minor version tags so that rebuilds pick up patch releases automatically.

* [Starting Containers](5.1_run.md)
* [Running in Detached Mode](5.2_daemon.md)
* [Stopping Containers](5.3_stop.md)
* [Accessing a Running Container](5.4_attach_exec.md)
* [Exporting and Importing Containers](5.5_import_export.md)
* [Removing Containers](5.6_rm.md)
