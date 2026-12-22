## Appendix VII. Glossary

This appendix explains common terms used in the book.

## A

* **Alpine**: A lightweight Linux distribution often used as a base image to build small Docker images.
* **API (Application Programming Interface)**: The Docker daemon provides a RESTful API for clients and other programs.

## B

* **Base Image**: The image referenced by the `FROM` instruction in a Dockerfile, on top of which a new image is built. Common choices are operating system images, such as `ubuntu` and `alpine`, and language runtime images, such as `python` and `node`.
* **BuildKit**: Docker's image build engine. It supports parallel builds, cache import and export, and build-time mounts. It has been the default engine for building Linux images since Docker 23.0.
* **Buildx**: The Docker CLI plugin for builds. It uses BuildKit to provide features such as multi-platform image builds.

## C

* **Cgroups (Control Groups)**: A Linux kernel feature that limits and tracks the resources used by a group of processes, such as CPU, memory, disk I/O, and the number of processes.
* **Cluster**: A group of nodes, such as hosts or virtual machines, that work together. In the context of containers, the term often refers to a Kubernetes cluster.
* **Compose (Docker Compose)**: A tool for defining and running multi-container applications. A YAML file describes the application's services, networks, and volumes.
* **Container**: A running instance of an image. It adds a writable layer on top of the image's read-only layers and is isolated from other containers and the host.
* **containerd**: A container runtime and CNCF graduated project. It transfers and stores images and manages the container lifecycle. Both Docker and Kubernetes can use it.

## D

* **Daemon**: Docker's background process, `dockerd`. It handles Docker API requests and manages objects such as images, containers, networks, and volumes.
* **Docker**: An open-source container platform that packages applications and their dependencies as images and runs them as containers.
* **Docker Desktop**: A desktop application for macOS, Windows, and Linux that includes Docker Engine, the Docker CLI, Docker Compose, Kubernetes, and other components.
* **Docker Hub**: The public registry run by Docker, Inc. It is the default registry for Docker.
* **Dockerfile**: A text file that describes how to build an image. Docker follows its instructions to build the image.

## E

* **etcd**: A strongly consistent distributed key-value store. Kubernetes uses it to store cluster state.

## I

* **Image**: A read-only template for creating containers. It contains the application's filesystem and runtime configuration.

## K

* **Kubernetes (K8s)**: An open-source container orchestration engine that automates the deployment, scaling, and management of containerized applications.

## L

* **Layer**: An image consists of multiple read-only layers. The `RUN`, `COPY`, and `ADD` instructions in a Dockerfile create new filesystem layers. A union file system overlays the layers to form a complete filesystem.

## M

* **Multi-Stage Build**: The use of multiple `FROM` instructions in a single Dockerfile. Only the required build artifacts are copied from earlier stages to the final stage, which reduces the image size.

## N

* **Namespace**: A Linux kernel feature that isolates system resources such as processes, networks, and mount points, so that processes in a container see only their own set.
* **Node**: A physical or virtual machine that runs workloads in a container cluster such as Kubernetes.

## O

* **OCI (Open Container Initiative)**: A Linux Foundation project that maintains three specifications covering container runtimes, image formats, and image distribution.
* **Orchestration**: Automated deployment, scheduling, scaling, and network configuration of containers. Common tools include Kubernetes and Docker Swarm.

## P

* **Pod**: The smallest deployable computing unit in Kubernetes. It contains one or more closely related containers that share a network namespace and can share storage volumes.
* **Prometheus**: An open-source monitoring and alerting system and CNCF graduated project, often used to monitor containers and Kubernetes clusters.

## R

* **Registry**: A service that stores and distributes images, such as Docker Hub.
* **Repository**: A collection of images for the same software, such as `nginx`. Tags distinguish the versions. A registry can contain multiple repositories.

## S

* **Swarm (Docker Swarm)**: The cluster management and orchestration features built into Docker Engine. They combine multiple Docker hosts into a cluster. During maintenance, administrators typically set a node's availability to `Drain`. This affects only Swarm service scheduling and leaves standalone containers running on the node.

## U

* **UFS (Union File System)**: A filesystem that overlays multiple directories into a single view and saves writes only in the top layer. On Linux, Docker typically uses OverlayFS.

## V

* **Volume**: Storage managed by Docker and mounted at a directory in a container, bypassing the union file system. Use volumes to persist data or share files among containers.
