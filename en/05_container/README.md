# Chapter 5. Managing Containers

A container isolates one or more applications and their runtime environment. A virtual machine runs applications within a complete guest operating system, including its runtime and system services.

This chapter covers the container lifecycle, from creation and startup to shutdown and removal.

## A Note on Version Numbers

The examples use the following conventions for image versions.

- **Official images**. For `ubuntu`, `nginx`, `mysql`, and similar images, prefer a release tag such as `ubuntu:24.04` or `mysql:8.4` to `latest` for more reproducible results.
- **Image tag conventions**:
  - `latest`, `v1.0.0`, and similar tags: Tags for custom images. The examples specify a particular version.
  - `24.04`, `8.4`: Stable release branches of official images.
  - **Production deployments**. Specify an exact version such as `nginx:1.28.0` or `mysql:8.4.4` to make deployments reproducible and upgrades explicit.

For **base images in Dockerfiles**, [Chapter 7](../07_dockerfile/README.md) recommends major or minor version tags so rebuilds can pick up patch releases automatically.

* [Starting Containers](5.1_run.md)
* [Running in Detached Mode](5.2_daemon.md)
* [Stopping Containers](5.3_stop.md)
* [Accessing a Running Container](5.4_attach_exec.md)
* [Exporting and Importing Containers](5.5_import_export.md)
* [Removing Containers](5.6_rm.md)
