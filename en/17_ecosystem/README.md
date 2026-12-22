# Chapter 17. The Container Ecosystem

This chapter introduces widely used container tools and runtimes other than Docker. These projects change quickly, so check the official release notes and confirm version compatibility before you use them.

## Chapter Contents

* [Introducing Fedora CoreOS](17.1_coreos_intro.md)
  * A minimal, automatically updating operating system for containers.

* [Installing Fedora CoreOS](17.2_coreos_install.md)
  * Write a Butane configuration and use it for the installation.

* [Podman](17.3_podman.md)
  * A daemonless container engine with a Docker-compatible command line.

* [Buildah](17.4_buildah.md)
  * A tool that builds images from Dockerfiles or shell scripts.

* [Skopeo](17.5_skopeo.md)
  * A tool for inspecting images and copying them between registries.

* [containerd](17.6_containerd.md)
  * The container runtime used by Docker and many Kubernetes clusters.

* [Secure Container Runtimes](17.7_secure_runtime.md)
  * Kata Containers and gVisor, which strengthen isolation with virtual machines or a user-space kernel.

* [WebAssembly](17.8_wasm.md)
  * How Wasm differs from containers, and how to run it through containerd.

## Related Docker Products

In addition to Engine, Buildx, and Compose, which this book covers, Docker offers the following features and services. This chapter does not discuss them further:

* [Docker Model Runner](https://docs.docker.com/ai/model-runner/) runs local AI models in Docker Desktop or Docker Engine and provides APIs compatible with OpenAI and Ollama.
* [Docker Build Cloud](https://docs.docker.com/build-cloud/) builds images on BuildKit instances in the cloud and shares the build cache across a team.
* [Docker Offload](https://docs.docker.com/offload/) moves container builds and execution to the cloud. It suits development environments that cannot use nested virtualization.
* [Enhanced Container Isolation](https://docs.docker.com/desktop/enterprise/hardened-desktop/enhanced-container-isolation/) is an enterprise feature of Docker Desktop. It strengthens container isolation by using user namespaces, restricting sensitive mounts, and intercepting system calls.
