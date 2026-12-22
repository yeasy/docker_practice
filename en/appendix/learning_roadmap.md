## Appendix VIII. A Study Plan for Docker

This appendix provides a staged learning roadmap, a map of topic dependencies, certification exam details, and common interview questions.

### Learning Stages

You can learn Docker in four stages. The time figures are rough estimates. Adjust them to your background and the time you have each week.

#### Stage 1: Getting Started (Weeks 1–2)

**Learning objectives:**

- Understand the fundamentals of containerization
- Run and manage simple containers
- Learn basic image and repository operations

**Core topics:**
```text
Introduction to Docker
├── Why use Docker?
├── Containers vs. virtual machines
└── Three core Docker concepts
    ├── Images
    ├── Containers
    └── Repositories

Basic commands
├── docker run / create / start / stop / rm
├── docker ps / logs / exec / inspect
├── docker pull / push / tag
└── docker build -t

Docker installation and configuration
├── Installation on Linux
├── Installation on macOS and Windows
├── Registry mirror configuration
└── User and permission settings
```
**Learning resources:**

- [Learn Docker](https://docs.docker.com/learn/), the official learning paths
- Chapters 1–3 in the introductory part of this book, covering Docker, basic concepts, and installation
- [Docker CLI reference](https://docs.docker.com/reference/cli/docker/)

**Time commitment:**

- Theory: 3–4 hours
- Hands-on practice: 8–10 hours

**Check your progress:**

You know the basics when you can complete these tasks:

1. Run the official Nginx image, map its port to 8080, and visit `http://localhost:8080`.
2. Use `docker exec` to enter the container and edit the home page.
3. Write a Dockerfile that packages the edited home page as a new image.
4. Push the image to Docker Hub (requires an account).

#### Stage 2: Core Development Skills (Weeks 3–6)

**Learning objectives:**

- Master Dockerfile syntax
- Build images for your own applications
- Understand data management and network configuration
- Become familiar with orchestration using Docker Compose

**Core topics:**
```text
Dockerfile instructions in depth
├── FROM / RUN / COPY / ADD
├── WORKDIR / ENV / ARG
├── EXPOSE / CMD / ENTRYPOINT
├── VOLUME / USER / HEALTHCHECK
└── Best practices and performance optimization
    ├── How layer caching works
    ├── Reducing image size
    ├── Multi-stage builds
    └── Security best practices

Container data management
├── Volumes
│   ├── Named volumes
│   ├── Anonymous volumes
│   └── Best practices for mounting volumes
├── Bind mounts
│   ├── Mapping host paths
│   └── Permissions and isolation
└── tmpfs mounts
    └── Temporary file systems

Container networking
├── Network types
│   ├── bridge (default)
│   ├── host
│   ├── overlay
│   └── macvlan / ipvlan
├── Port mapping
├── Communication between containers
├── DNS configuration
└── Custom networks

Docker Compose
├── Writing compose.yaml
├── Defining services
├── Configuring volumes
├── Configuring networks
├── Dependencies
├── Environment variables
└── Commands
    ├── up / down / ps / logs
    ├── exec / run
    └── build / push
```
**Learning resources:**

- Chapters 4–6 in the introductory part of this book (images, containers, and repositories) and Chapters 7–11 in the intermediate part
- [Docker’s official best practices](https://docs.docker.com/build/building/best-practices/)
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)

**Time commitment:**

- Theory: 8–10 hours
- Hands-on practice: 30–40 hours

**Hands-on projects:**
```text
Project 1: Python web application (Flask/Django)
- Write a multi-stage Dockerfile
- Configure a database using Compose
- Set up a development environment with hot reloading

Project 2: Node.js microservices
- Reduce image size
- Configure multiple services in Compose
- Set up networking and environment variables

Project 3: Containerizing a database
- Configure PostgreSQL/MySQL
- Persist data
- Develop a backup and recovery strategy
```

#### Stage 3: Production Optimization (Weeks 7–12)

**Learning objectives:**

- Master container security best practices
- Understand performance monitoring and optimization
- Learn container orchestration fundamentals with Kubernetes
- Become familiar with CI/CD integration

**Core topics:**
```text
Container security
├── Image security
│   ├── Vulnerability scanning (Trivy/Grype/Snyk)
│   ├── Image signing and verification (Cosign)
│   ├── SBOM generation and management
│   └── Supply chain security
├── Runtime security
│   ├── Users and permissions
│   ├── Linux capabilities
│   ├── AppArmor and SELinux
│   ├── Rootless containers
│   └── Secure access to the Docker socket
└── Host security
    ├── API access control
    ├── TLS authentication
    └── Audit logs

Performance monitoring and optimization
├── Monitoring metrics
│   ├── CPU / memory / network / I/O
│   └── Application-level metrics
├── Monitoring tools
│   ├── docker stats
│   ├── cAdvisor
│   ├── Prometheus
│   └── Grafana
├── Performance optimization
│   ├── Reducing image size
│   ├── Memory and CPU limits
│   ├── Diagnosing and resolving out-of-memory (OOM) issues
│   └── Network performance optimization
└── Log management
    ├── Logging driver configuration
    ├── ELK Stack
    └── Log aggregation

Container orchestration fundamentals
├── Core Kubernetes concepts
│   ├── Pod / Deployment / Service
│   ├── ConfigMap / Secret
│   └── Health checks and automatic recovery
├── Container runtimes
│   ├── containerd
│   ├── CRI-O
│   └── Docker Engine (through cri-dockerd)
├── Network plugins
│   ├── CNI standard
│   ├── Calico / Flannel / Cilium
│   └── Network policies
└── Storage and stateful applications
    ├── PV / PVC
    ├── StorageClass
    └── StatefulSet

CI/CD integration
├── GitHub Actions
│   ├── Building and pushing images
│   ├── Security scanning
│   └── Automated testing
├── GitLab CI
├── Docker integration with Jenkins
└── Drone

Tools in the ecosystem
├── Buildx (multi-architecture builds)
├── Skopeo (image management)
├── Podman (Docker alternative)
└── Buildah (image builds)
```
**Learning resources:**

- Chapters 12–21 of this book, covering advanced topics and hands-on projects
- [Official Kubernetes documentation](https://kubernetes.io/docs/)
- [CNCF Trail Map](https://github.com/cncf/trailmap)

**Time commitment:**

- Theory: 15–20 hours
- Hands-on practice: 60–80 hours

**Hands-on projects:**
```text
Project 1: Secure image build pipeline
- Integrate Trivy scanning
- Sign and verify images
- Generate SBOM documents

Project 2: Complete monitoring stack
- Set up Prometheus + Grafana
- Configure alert rules
- Collect and analyze performance data

Project 3: CI/CD pipeline
- Configure GitHub Actions or GitLab CI
- Automate image builds
- Run security scans and compliance checks
- Automate deployment to Kubernetes

Project 4: Kubernetes cluster deployment
- Set up a local K3s or kind cluster
- Deploy stateful applications
- Configure persistent storage
```

#### Stage 4: Advanced Topics (Week 13 and Beyond)

**Learning objectives:**

- Master advanced Kubernetes features
- Understand how container runtimes work internally
- Design and optimize large-scale container platforms
- Contribute to open source projects

**Core topics:**
```text
Advanced Kubernetes features
├── Cluster management
│   ├── Node management and eviction
│   ├── Cluster autoscaling
│   └── Node affinity, taints, and tolerations
├── Storage orchestration
│   ├── Dynamic storage provisioning
│   ├── Managing stateful applications (StatefulSet)
│   └── Backup and disaster recovery
├── Service mesh
│   ├── Istio / Linkerd / Cilium
│   ├── Traffic management
│   └── Enhanced observability
├── Security and multitenancy
│   ├── Role-based access control (RBAC)
│   ├── Network Policy in depth
│   ├── Pod Security Standards (Pod Security Admission)
│   └── Admission controllers
└── Performance and scalability
    ├── Optimizing large clusters
    ├── Custom Operators
    └── Multi-cluster management

Container runtime internals
├── Linux kernel mechanisms
│   ├── Namespaces in depth
│   ├── Cgroup v1 and v2
│   ├── OverlayFS and UnionFS
│   └── SELinux and AppArmor
├── Container runtimes
│   ├── Reading the containerd source code
│   ├── How runc works
│   ├── gVisor and Kata
│   └── Firecracker
└── OCI standards
    ├── Image Spec
    ├── Runtime Spec
    └── Distribution Spec

DevOps engineering
├── Large-scale cluster management
│   ├── Helm / Kustomize
│   ├── GitOps (Flux / ArgoCD)
│   └── Configuration management
├── Disaster recovery and high availability
│   ├── Multi-cluster deployment
│   ├── Failover
│   └── Backup strategies
├── Cost optimization
│   ├── Resource requests and limits
│   ├── Autoscaling
│   └── Cost monitoring
└── Team collaboration
    ├── GitFlow workflow
    ├── Code review
    └── Writing documentation
```
**Open source projects to contribute to:**

- [Kubernetes](https://github.com/kubernetes/kubernetes)
- [Cilium](https://github.com/cilium/cilium)
- [Prometheus](https://github.com/prometheus/prometheus)
- [Docker/Moby](https://github.com/moby/moby)

### Topic Dependencies

The diagram shows a suggested learning order from top to bottom. You can study topics in the same row in parallel.

```text
Basic concepts
├── Containers vs. virtual machines
├── Three core Docker concepts
└── Basic commands
    ↓
Dockerfiles and image builds
├── Dockerfile instructions
├── Multi-stage builds
└── Image optimization
    ↓ ↓ ↓
Data management   Network configuration     Docker Compose
├── Volume        ├── Bridge              ├── Writing YAML
├── Bind Mount    ├── Overlay             ├── Multi-container orchestration
└── tmpfs         └── Custom networks     └── Development workflows
    ↓                 ↓                       ↓
    └─────────────────────────────────────────┘
          Hands-on development projects
          ├── Containerizing web applications
          ├── Containerizing databases
          ├── Microservices architecture
          └── Local development environments
              ↓
Container security           Performance optimization   Monitoring and logging
├── Image scanning           ├── Image size reduction   ├── Prometheus
├── Vulnerability management ├── Memory optimization    ├── Grafana
├── Image signing            ├── CPU optimization       └── ELK Stack
└── SBOM                     └── Diagnostic tools
    ↓                            ↓                          ↓
    └───────────────────────────────────────────────────────┘
          Production environments
          ├── CI/CD pipelines
          ├── Image registries
          ├── Centralized logging
          └── Alerting systems
              ↓
Kubernetes fundamentals
├── Pod / Service / Deployment
├── Resource management
├── Storage management
└── Network policies
    ↓
Advanced Kubernetes
├── StatefulSet / DaemonSet
├── Operator development
├── Cluster management
└── Service mesh
    ↓
Enterprise platform design
├── Multi-cluster management
├── GitOps workflows
├── Cost optimization
└── Open source contributions
```

### Recommended Learning Resources

For official documentation, release notes, and source code repositories, see [Appendix VI. Resources](resources.md).

#### Online Courses

- [Learn Docker](https://docs.docker.com/learn/): Official introductory exercises that you can complete in a browser
- [Introduction to Kubernetes (LFS158)](https://training.linuxfoundation.org/training/introduction-to-kubernetes/): An introductory Kubernetes course from the Linux Foundation
- [Pluralsight](https://www.pluralsight.com/cloud-guru): Courses on Docker, Kubernetes, and cloud platforms, including content from A Cloud Guru

#### Recommended Books

- *Docker Deep Dive* by Nigel Poulton: Explains Docker from basic use to internals
- 《Kubernetes 权威指南》, available in Chinese: A systematic introduction to how Kubernetes works and how to use it
- *Site Reliability Engineering: How Google Runs Production Systems*: Describes how to operate large production systems

#### Blogs

- [Official Docker blog](https://www.docker.com/blog/)
- [Official Kubernetes blog](https://kubernetes.io/blog/)
- [CNCF blog](https://www.cncf.io/blog/)

### Certification Guide

Fees and exam arrangements may change. Check the official pages before you register.

#### Docker Certification

Mirantis runs the Docker Certified Associate (DCA) exam. The [official page](https://training.mirantis.com/certification/dca-certification-exam/) gives the following details:

- Questions: 55, consisting of 13 multiple-choice questions and 42 discrete option multiple-choice (DOMC) questions
- Time limit: 90 minutes
- Fee: USD 199
- Valid for: 2 years
- Passing score: Not published

The domains are weighted as follows:

| Domain | Weight |
|------|------|
| Orchestration | 25% |
| Image Creation, Management, and Registry | 20% |
| Installation and Configuration | 15% |
| Networking | 15% |
| Security | 15% |
| Storage and Volumes | 10% |

The orchestration domain focuses on Swarm and also covers basic Kubernetes concepts. The exam includes Mirantis enterprise products, which this book does not cover. Study the materials listed in the official study guide for those topics.

Preparation tips:

1. Study Chapters 1–11 of this book to learn how to use images, containers, networks, storage, and Compose.
2. Follow the official study guide to practice managing Swarm services, networks, secrets, and nodes in a multi-node environment.
3. Become fluent with commands such as `docker build`, `docker run`, `docker inspect`, `docker service`, `docker stack`, `docker network`, and `docker volume`.

#### Kubernetes Certification

CNCF and the Linux Foundation offer three Kubernetes certifications. Each exam is a two-hour, hands-on online test that costs USD 445, and each certification is valid for two years. The exam curricula are in [cncf/curriculum](https://github.com/cncf/curriculum).

| Certification | Main topics | Passing score |
|------|----------|----------|
| [CKA](https://training.linuxfoundation.org/certification/certified-kubernetes-administrator-cka/) (Administrator) | Cluster installation, management, and troubleshooting | 66% |
| [CKAD](https://training.linuxfoundation.org/certification/certified-kubernetes-application-developer-ckad/) (Application Developer) | Application design, deployment, and maintenance | 66% |
| [CKS](https://training.linuxfoundation.org/certification/certified-kubernetes-security-specialist/) (Security Specialist) | Cluster and workload security. You must pass the CKA exam first. | 67% |

### Common Interview Questions and Key Points for Answers

#### Basic Concepts

**Q1: How do Docker containers differ from virtual machines?**

Key points:

```text
Virtual machines:
- Run through hardware virtualization with their own kernel
  and a complete operating system
- Startup time: Usually tens of seconds to minutes
- Extra memory: Usually hundreds of MB to several GB
- Virtualization overhead depends on the workload

Containers:
- Are processes on the host and share its kernel
- Startup time: Usually a few seconds or less
- Extra memory: Usually measured in MB
- Near-native performance

Trade-off: Containers start faster and run at higher density.
Virtual machines provide stronger isolation and can run
a different kernel from the host.
```
**Q2: What is a Docker image? How is it stored?**

Key points:

```text
What an image contains:
- A set of read-only filesystem layers, each recording
  the changes from the previous layer
- A configuration that includes the default command,
  environment variables, and target platform

How it is stored:
- RUN, COPY, and ADD instructions create new filesystem layers
- Layers are identified by content digest, so multiple images
  can share the same layers
- Starting a container adds a writable layer on top of the
  read-only layers. The writable layer belongs to the container,
  not to the image

Benefits:
- Shared base layers reduce storage and transfers
- Layer caching speeds up builds
```
**Q3: How do containers achieve isolation?**

Key points:

```text
1. Namespaces (isolate which resources are visible):
   - PID: Processes
   - Network: Network interfaces, routes, and ports
   - Mount: Mount points
   - UTS: Hostname
   - IPC: Interprocess communication
   - User: Users and groups (not enabled by default in Docker)
   - Cgroup: View of the cgroup hierarchy

2. Cgroups (limit resource usage):
   - CPU, memory, disk I/O, and number of processes

3. Linux capabilities:
   - Containers keep only some root privileges by default

4. seccomp:
   - Blocks some system calls by default

5. SELinux / AppArmor (mandatory access control)
```

#### Dockerfile Questions

**Q4: How can you reduce the size of a Docker image?**

Key points:

```text
1. Choose an appropriate base image. From smallest to largest:
   scratch < alpine:3.24 < python:3.14-slim < python:3.14

2. Use multi-stage builds:
   - Keep build tools in the build stage only
   - Include only the files needed at run time in the final stage
   - Suitable for Go, Java, Node.js, and other projects

3. Clear package manager caches in the same RUN instruction:
   apt-get install ... && rm -rf /var/lib/apt/lists/*
   dnf install ... && dnf clean all
   apk add --no-cache ...
   pip install --no-cache-dir ...

4. Skip recommended packages that are not required:
   apt-get install --no-install-recommends

5. Use .dockerignore:
   Keep COPY . . from copying unrelated files into the image

6. Strip debug symbols:
   Go: -ldflags="-w -s"
   C/C++: strip binary
```
**Q5: What is the difference between CMD and ENTRYPOINT?**

Key points:

```text
CMD:
- Defines the container’s default command
- Can be overridden at runtime: docker run image_name custom_cmd
- If a Dockerfile contains multiple CMD instructions, only the last takes effect

ENTRYPOINT:
- Defines the program the container runs
- Arguments after the image name in docker run are appended to it
- Use docker run --entrypoint to replace it
- CMD can supply its default arguments

Recommended usage:
ENTRYPOINT ["python", "app.py"]
CMD ["--port", "8000"]

# Running docker run image --debug executes:
# python app.py --debug
```

#### Networking and Storage Questions

**Q6: How do Docker network drivers differ?**

Key points:

```text
bridge (default):
- Connects containers to a virtual bridge on the host
- Exposes services through port mappings
- User-defined bridge networks let containers reach each other by name

host:
- The container uses the host's network stack directly
- No network isolation and no port mapping. The -p option has no effect

overlay:
- Uses VXLAN for cross-host communication in Swarm
- Uses UDP port 4789 for data traffic by default
- Adds encapsulation overhead
- Kubernetes typically uses CNI plugins for cross-host networking

macvlan / ipvlan:
- Containers use IP addresses on the physical network
- macvlan gives each container its own MAC address.
  ipvlan containers share the parent interface's MAC address
- Used to integrate containers with physical networks

none:
- Only the loopback interface. No access to external networks
```
**Q7: What is the difference between a volume and a bind mount?**

Key points:

```text
Volume:
- Created and managed by Docker
- Stored in /var/lib/docker/volumes/ by default on Linux
- Does not depend on the host's directory structure
- Can use remote storage through volume drivers
- Suited to data that must persist, such as databases

Bind mount:
- Mounts a specific directory or file from the host
- Depends on the host's directory structure and file permissions
- The container can modify files on the host
- Suited to mounting source code in development and
  configuration files in deployment

tmpfs:
- Keeps data in memory only. The data is lost when the container stops
- Suited to temporary files and sensitive data that should not
  be written to disk
```

#### Security and Production Questions

**Q8: How can you improve Docker security?**

Key points:

```text
Image security:
- Use official images or images from trusted sources
- Scan regularly for vulnerabilities (Trivy/Grype)
- Verify image signatures (Cosign)
- Generate and manage SBOMs

Running containers:
- Run as a non-root user
- Use a read-only root filesystem (--read-only)
- Drop Linux capabilities you do not need (--cap-drop)
- Limit memory, CPU, and the number of processes
- Enable seccomp, plus AppArmor or SELinux

Host security:
- Use SSH or mutual TLS for remote access to the API
- Do not mount /var/run/docker.sock in containers
- Use rootless mode
- Update Docker regularly

Network security:
- Use user-defined networks to isolate applications from each other
- Publish only the ports you need, and bind internal services to 127.0.0.1
```
**Q9: How do you diagnose and resolve an out-of-memory (OOM) kill in a container?**

Key points:

```text
Diagnosis:
1. Check whether the container ran out of memory:
   docker inspect --format '{{.State.OOMKilled}}' <container>

2. Check the host's kernel log:
   sudo dmesg -T | grep -i 'out of memory'

3. Monitor memory usage:
   docker stats <container>
   docker top <container> -eo pid,rss,args

Solutions:
1. Check the application for memory leaks:
   Use memory analysis tools (such as Java heap dumps or Go pprof)

2. Keep the runtime's heap limit below the container's memory limit:
   Java: -XX:MaxRAMPercentage
   Node.js: --max-old-space-size

3. If the usage is reasonable, raise the memory limit:
   docker update -m 2g --memory-swap 2g <container>
   (Changing only -m fails if the existing swap limit is lower
   than the new memory limit)
```
**Q10: How do you integrate Docker into a CI/CD pipeline?**

Key points:

```text
Build and test:
- Triggered by a push or pull request
- Run unit tests
- Build the image with docker build, and tag it with the Git commit
  hash and version number
- Scan for vulnerabilities with a tool such as Trivy

Release:
- Push the image to a registry and record its digest
- Generate and save an SBOM and build provenance
- Sign the image digest with Cosign

Deploy:
- Verify the image signature
- Reference the image digest in the deployment configuration
- Sync to the cluster with a tool such as Argo CD or Flux

Monitor:
- Collect logs and metrics, and alert on anomalies
- Roll back to the previous image digest if there is a problem
```

### Learning Progress Tracker Template

```markdown
# Docker Learning Progress Tracker

## Stage 1: Getting Started
- [ ] Complete Chapters 1–3
- [ ] Complete the basic command exercises
- [ ] Create your first image and push it to Docker Hub

## Stage 2: Core Development Skills
- [ ] Complete Chapters 4–11
- [ ] Containerize a web application with a multi-stage build
- [ ] Use Compose to deploy a multi-container application with a database
- [ ] Back up and restore a volume

## Stage 3: Production Optimization
- [ ] Complete Chapters 12–21
- [ ] Add vulnerability scanning and signing to your images
- [ ] Set up a monitoring and logging system
- [ ] Configure a CI/CD pipeline
- [ ] Deploy an application to a local Kubernetes cluster

## Stage 4: Advanced Topics
- [ ] Study advanced Kubernetes features and service meshes
- [ ] Study how container runtimes work internally
- [ ] Contribute to an open source project

## Certification Goals (Optional)
- [ ] DCA
- [ ] CKA
- [ ] CKAD
```

### Quick Reference

The following are the most common commands. For the complete list, see [Appendix III](command/docker.md).

```bash
# Image management
docker build -t image:tag .               # Build an image
docker images                             # List images
docker rmi image:tag                      # Remove an image
docker tag source:tag target:tag          # Tag an image
docker push registry/image:tag            # Push an image
docker pull image:tag                     # Pull an image
docker history image:tag                  # View image history
docker inspect image:tag                  # View image details

# Container management
docker run [OPTIONS] image                # Create and start a container
docker ps [-a]                            # List running (all) containers
docker stop/start/restart container       # Stop, start, or restart a container
docker rm container                       # Remove a stopped container
docker logs [-f] container                # View logs
docker exec -it container cmd             # Run a command in a running container
docker inspect container                  # View container details
docker stats [container]                  # View resource usage

# Network management
docker network ls                         # List networks
docker network create name                # Create a network
docker network connect name container     # Connect a container to a network
docker network inspect name               # View network details

# Volume management
docker volume ls                          # List volumes
docker volume create name                 # Create a volume
docker volume rm name                     # Remove a volume
docker volume inspect name                # View volume details

# Docker Compose
docker compose up [-d]                    # Create and start services
docker compose down                       # Stop and remove containers and networks
docker compose ps                         # List the services' containers
docker compose logs [-f] [service]        # View logs
docker compose exec service cmd           # Run a command in a service's container
docker compose build                      # Build service images
```
