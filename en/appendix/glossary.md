## Appendix 7: Glossary

This appendix defines technical terms commonly used throughout the book.

## A

* **Alpine**: A lightweight Linux distribution often used as a base image to build small Docker images.
* **API (Application Programming Interface)**: The Docker daemon provides a RESTful API that clients and external programs use to interact with it.

## B

* **Base Image**: An image with no parent image, typically a minimal operating system installation such as `ubuntu` or `alpine`.
* **BuildKit**: Docker's next-generation build engine. It improves build performance and cache management and supports concurrent builds.
* **Buildx**: A Docker CLI plugin that extends Docker's build capabilities and supports all advanced BuildKit features, such as building images for multiple system architectures.

## C

* **Cgroups (Control Groups)**: A Linux kernel feature that limits, tracks, and isolates the physical resources used by groups of processes, including CPU, memory, and disk I/O.
* **Cluster**: A group of nodes, such as hosts or virtual machines, that work together. In the context of containers, the term often refers to a Kubernetes cluster.
* **Compose (Docker Compose)**: A tool for defining and running multi-container Docker applications. It uses a YAML file to configure application services.
* **Container**: An isolated, running instance of an image with an additional writable filesystem layer.
* **Containerd**: An industry-standard container runtime whose primary role is to manage the lifecycle of containers on a host, including creation, startup, shutdown, and removal.

## D

* **Daemon**: Docker's background process. It receives and handles Docker API requests and manages objects such as images, containers, networks, and volumes.
* **Docker**: An open-source application container engine that lets developers package applications and their dependencies into portable containers and deploy them on machines running any popular Linux or Windows distribution.
* **Docker Desktop**: A desktop application for macOS and Windows that includes Docker Engine, the Docker CLI client, Docker Compose, Kubernetes, and other components.
* **Docker Hub**: Docker's official public registry service for storing and distributing container images.
* **Dockerfile**: A text file containing commands for assembling an image. Docker reads the instructions in the `Dockerfile` to build the image automatically.

## E

* **Etcd**: A highly available, strongly consistent distributed key-value store often used for service discovery and for managing state and configuration in container clusters such as Kubernetes.

## I

* **Image**: A Docker image is a read-only template containing instructions for creating a Docker container.

## K

* **Kubernetes (K8s)**: An open-source container orchestration engine that automates the deployment, scaling, and management of containerized applications.

## L

* **Layer**: A Docker image consists of multiple read-only layers. Each layer typically represents the result of one Dockerfile instruction. A union file system (UFS) overlays these layers to form a complete filesystem.

## M

* **Multi-Stage Build**: A Dockerfile feature that lets you use multiple `FROM` instructions in a single Dockerfile and copy the required build artifacts from one stage to another, substantially reducing the size of the final image.

## N

* **Namespace**: A Linux kernel feature that isolates system resources such as processes, networks, and mount points, making a container appear to be an independent operating system.
* **Node**: A physical or virtual machine that runs workloads in a container cluster such as Kubernetes.

## O

* **OCI (Open Container Initiative)**: An initiative by several industry leaders to develop open industry standards for container runtimes and image formats.
* **Orchestration**: Systems and techniques for automating container deployment, management, scaling, and network configuration. Kubernetes is one example.

## P

* **Pod**: The smallest deployable computing unit in Kubernetes. It contains one or more closely related containers that share a network namespace and storage.
* **Prometheus**: An open-source systems monitoring and alerting toolkit widely used in cloud-native monitoring systems.

## R

* **Registry**: A server that stores and distributes Docker images and supports image uploads and downloads.
* **Repository**: A collection of all images for a particular application, typically identified by the image name. A registry can contain multiple repositories.

## S

* **Swarm (Docker Swarm)**: Docker's native clustering and orchestration tool. It combines multiple Docker hosts into a single virtual pool of Docker hosts. During maintenance, administrators typically set a node's availability to `Drain`. This affects only Swarm service scheduling and leaves standalone containers running on the node.

## U

* **UFS (Union File System)**: A lightweight, high-performance layered filesystem that allows filesystem changes to be overlaid one layer at a time.

## V

* **Volume**: A special directory designed to bypass the union file system and provide persistent storage for container data or share files among multiple containers.
