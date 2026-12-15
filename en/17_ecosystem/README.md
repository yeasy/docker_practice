# Chapter 17 Other Technologies in the Container Ecosystem

> **Version note**: The tools and runtimes covered in this chapter, including Podman, Buildah, Skopeo, containerd, Kata Containers, gVisor, and WasmEdge, are all under active development. We recommend the following:
> - Check each project's official documentation for the latest version.
> - Verify version compatibility before deploying to production.
> - Review official release notes for major changes.

This chapter covers technologies in the container ecosystem beyond Docker and Kubernetes.

Docker's own ecosystem is also expanding into cloud builds, local AI inference, and enterprise desktop security. The following offerings deserve particular attention:

* **Docker Model Runner** manages, runs, and serves local AI models in Docker Desktop or Docker Engine. It supports OpenAI- and Ollama-compatible APIs and can manage model files in formats such as GGUF and Safetensors as OCI artifacts.
* **Docker Build Cloud** speeds up local and CI builds with remote BuildKit instances and a shared build cache. It works well for multiplatform images and teams that share a build cache.
* **Docker Offload** moves container builds and execution to the cloud. It suits virtual desktop infrastructure (VDI), local machines with limited resources or permissions, and development environments without nested virtualization support.
* **Hardened Docker Desktop / Enhanced Container Isolation (ECI)** reduces the risk of container escapes on desktops through stronger namespace isolation, protection for sensitive mounts, and system call restrictions.

## Chapter Contents

* [Introduction to Fedora CoreOS](17.1_coreos_intro.md)
  * An operating system designed for containerized workloads.

* [Installing and Configuring Fedora CoreOS](17.2_coreos_install.md)
  * CoreOS installation methods and basic configuration.

* [Podman](17.3_podman.md)
  * A next-generation daemonless container engine compatible with the Docker CLI.

* [Buildah](17.4_buildah.md)
  * A tool for building OCI container images without a daemon.

* [Skopeo](17.5_skopeo.md)
  * A powerful tool for inspecting and managing container images remotely.

* [containerd](17.6_containerd.md)
  * A core container runtime that underpins the modern container ecosystem.

* [Secure Container Runtimes](17.7_secure_runtime.md)
  * Technologies such as Kata Containers and gVisor that improve security through stronger isolation.

* [WebAssembly](17.8_wasm.md)
  * A promising lightweight, cross-platform binary instruction format.
