## Appendix 8: Docker Learning Roadmap and Knowledge Map

This appendix provides a learning roadmap, a map of topic dependencies, a certification guide, and common interview questions to help you build expertise in Docker and DevOps quickly.

### Learning Stages

Learning Docker involves four successive stages, each with specific objectives and time commitments.

#### Stage 1: Getting Started (Weeks 0–2)

**Learning objectives:**

- Understand the fundamentals of containerization
- Run and manage simple containers
- Learn basic image and repository operations

**Core topics:**
```text
Introduction to Docker
├── Why use Docker?
├── Containers vs. virtual machines vs. cloud computing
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

- [Official tutorial](https://docs.docker.com/get-started/)
- Chapters 1–3 in the introductory part of this book, covering Docker, basic concepts, and installation
- [Docker CLI reference](https://docs.docker.com/reference/cli/docker/)

**Time commitment:**

- Theory: 3–4 hours
- Hands-on practice: 8–10 hours
- Total: 2 weeks

**Check your progress:**
```bash
# Complete the following tasks to demonstrate that you know the basics
1. Run the official nginx image and visit http://localhost
2. Use docker exec to enter the container and edit the home page
3. Commit the changes to a new image
4. Push the image to Docker Hub (requires an account)
```

#### Stage 2: Core Development Skills (Weeks 2–6)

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
│   └── macvlan
├── Port mapping
├── Connecting containers
├── DNS configuration
└── Custom networks

Docker Compose
├── Writing compose.yml/docker-compose.yml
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
- Hands-on practice: 30–40 hours across several projects
- Total: 4–6 weeks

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

#### Stage 3: Production Optimization (Weeks 6–12)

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
│   └── Docker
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
- [CNCF learning roadmap](https://landscape.cncf.io/)

**Time commitment:**

- Theory: 15–20 hours
- Hands-on practice: 60–80 hours across several production-grade projects
- Total: 6–12 weeks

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
- Set up a local K3s/Kind cluster
- Deploy stateful applications
- Configure persistent storage
```

#### Stage 4: Developing Expertise (Week 12 and Beyond)

**Learning objectives:**

- Master advanced Kubernetes features
- Understand how container runtimes work internally
- Design and optimize large-scale container platforms
- Contribute to the open source community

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
    └── Cluster federation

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
    └── Runtime Spec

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
    └── Documentation and sharing best practices
```
**Opportunities to contribute:**

- [Kubernetes](https://github.com/kubernetes/kubernetes)
- [Cilium](https://github.com/cilium/cilium)
- [Prometheus](https://github.com/prometheus/prometheus)
- [Docker/Moby](https://github.com/moby/moby)

### Topic Dependencies

```text
Basic concepts (Weeks 0–2)
├── Containers vs. virtual machines
├── Three core Docker concepts
└── Basic commands
    ↓
Dockerfiles and image builds (Weeks 2–4)
├── Dockerfile instructions
├── Multi-stage builds
└── Image optimization
    ↓ ↓ ↓
Data management ← Network configuration ← Docker Compose (Weeks 4–6)
├── Volume        ├── Bridge              ├── Writing YAML
├── Bind Mount    ├── Overlay             ├── Multi-container orchestration
└── tmpfs         └── Custom networks     └── Development workflows
    ↓                 ↓                       ↓
    └─────────────────────────────────────────┘
          Hands-on development projects (Weeks 6–10)
          ├── Containerizing web applications
          ├── Containerizing databases
          ├── Microservices architecture
          └── Local development environments
              ↓
Container security         ← Performance optimization ← Monitoring and logging (Weeks 10–14)
├── Image scanning           ├── Image size reduction   ├── Prometheus
├── Vulnerability management ├── Memory optimization    ├── Grafana
├── Image signing            ├── CPU optimization       └── ELK Stack
└── SBOM                     └── Diagnostic tools
    ↓                            ↓                          ↓
    └───────────────────────────────────────────────────────┘
          Secure production environments (Weeks 14–18)
          ├── CI/CD pipelines
          ├── Image registries
          ├── Centralized logging
          └── Alerting systems
              ↓
Kubernetes fundamentals (Weeks 18–24)
├── Pod / Service / Deployment
├── Resource management
├── Storage management
└── Network policies
    ↓
Advanced Kubernetes (Weeks 24–36)
├── StatefulSet / DaemonSet
├── Operator development
├── Cluster management
└── Service mesh
    ↓
Enterprise platform design (Week 36 and beyond)
├── Multi-cluster management
├── GitOps workflows
├── Cost optimization
└── Open source contributions
```

### Recommended Learning Resources

#### Official Documentation

| Resource | URL | Rating |
|------|-----|--------|
| Official Docker documentation | [docs.docker.com](https://docs.docker.com) | ⭐⭐⭐⭐⭐ |
| Docker Hub | [hub.docker.com](https://hub.docker.com) | ⭐⭐⭐⭐⭐ |
| Official Kubernetes documentation | [kubernetes.io/docs](https://kubernetes.io/docs) | ⭐⭐⭐⭐⭐ |
| CNCF Landscape | [landscape.cncf.io](https://landscape.cncf.io) | ⭐⭐⭐⭐ |

#### Online Courses

- **Udemy**: Comprehensive Docker and Kubernetes courses (70–100 hours)
- **Linux Academy**: Linux and container management
- **A Cloud Guru**: AWS/Azure container services
- **Pluralsight**: Docker and the container ecosystem

#### Recommended Books

- *Docker Deep Dive* by Nigel Poulton, available in Chinese translation as *Docker Explained*
- *The Definitive Guide to Kubernetes* — Essential reading for an in-depth understanding of Kubernetes
- *Site Reliability Engineering: How Google Runs Production Systems* — Best practices for production environments

#### Blogs and Communities

- [Official Docker blog](https://www.docker.com/blog/)
- [Official Kubernetes blog](https://kubernetes.io/blog/)
- [CNCF blog](https://www.cncf.io/blog/)
- [DZone Cloud Architecture](https://dzone.com/cloud-architecture)

### Certification Guide

#### Docker Certification

**Docker Certified Associate (DCA)**

Exam details:

- Questions: 55
- Time limit: 90 minutes
- Passing score: 73% (about 41 questions)
- Fee: $199 USD
- Valid for: 2 years

Exam topic weights:
```text
Images and registries (20%)
- Building and managing images
- Image layers and caching
- Private registry configuration

Running containers (15%)
- Container lifecycle
- Resource limits
- Container isolation

Networking (15%)
- Network drivers
- Container communication
- Port mapping

Storage (10%)
- Volume management
- Data persistence
- Bind mounts

Orchestration (20%)
- Docker Compose
- Docker Swarm fundamentals

Security (15%)
- Users and permissions
- Secret management
- Image security
- Daemon security

Logging (5%)
- Logging drivers
- Event handling
```
Preparation tips:
```bash
# 1. Study Chapters 1–11 of this book (beginner through intermediate)
# 2. Complete 20+ hands-on projects
# 3. Consult the official study guide
# See Docker’s official learning resources at https://www.docker.com/resources/

# 4. Take practice exams
- Linux Academy DCA practice questions
- Whizlabs DCA practice exams

# 5. Focus on mastering these commands
docker build / push / pull / tag
docker run / exec / logs / inspect / ps
docker volume / network / service
docker compose up / down / logs / ps
docker stats / events / inspect
```

#### Kubernetes Certification

**Certification path:**

1. **CKA - Certified Kubernetes Administrator**
   - Difficulty: High
   - Duration: 3 hours (hands-on)
   - Fee: $395
   - Topics: Cluster installation, management, and troubleshooting

2. **CKAD - Certified Kubernetes Application Developer**
   - Difficulty: Moderate
   - Duration: 2 hours (hands-on)
   - Fee: $395
   - Topics: Application development and deployment

3. **CKS - Certified Kubernetes Security Specialist**
   - Difficulty: Very high
   - Duration: 2 hours (hands-on)
   - Fee: $395
   - Topics: Security best practices

### Common Interview Questions and Key Points for Answers

#### Basic Concepts

**Q1: How do Docker containers differ from virtual machines?**

A (key points):
```text
Virtual machines:
- Full operating system environment (gigabytes)
- Startup time: Minutes
- Isolation: Full hardware-level isolation
- Performance overhead: High (5–20%)

Containers:
- Share the kernel and include the application and its dependencies (megabytes)
- Startup time: Seconds
- Isolation: Process-level isolation (namespaces/cgroups)
- Performance overhead: Low (1–5%)

Summary: Containers are lighter, start faster, and allow more instances per host.
```
**Q2: What is a Docker image? How is it stored?**

A (key points):
```text
What an image is:
- A read-only file system snapshot
- A layered storage structure
- Each layer contains the changes from the previous layer

How it is stored:
- Union FS: Multiple read-only layers + one writable layer
- Each RUN/COPY/ADD instruction creates a layer
- Storing only the differences between layers saves space

Benefits:
- Shared base layers reduce storage requirements
- Layer caching speeds up builds
- Images can be distributed efficiently
```
**Q3: How do containers achieve isolation?**

A (key points):
```text
Mechanisms:
1. Namespaces (resource isolation):
   - PID namespace: Process isolation
   - Network namespace: Network isolation
   - Mount namespace: File system isolation
   - UTS namespace: Hostname isolation
   - IPC namespace: Interprocess communication isolation

2. Cgroups (resource limits):
   - Limit CPU usage
   - Limit memory usage
   - Limit disk I/O
   - Limit network bandwidth

3. Linux capabilities (privilege control):
   - Drop unnecessary root privileges
   - Restrict container capabilities

4. SELinux / AppArmor (mandatory access control)
```

#### Dockerfile Questions

**Q4: How can you reduce the size of a Docker image?**

A (key points):
```text
1. Choose an appropriate base image:
   scratch < alpine:3.21 < python:3.14-slim < python:3.14

2. Use multi-stage builds:
   - Keep compilation tools in the build stage only
   - Include only the final binary in the runtime stage
   - Common use cases: Go, Node.js, Java

3. Clear package manager caches:
   apt-get clean && rm -rf /var/lib/apt/lists/*
   yum clean all && rm -rf /var/cache/yum
   pip install --no-cache-dir

4. Combine RUN instructions:
   Reduce the number of image layers

5. Use .dockerignore:
   Exclude unnecessary files from the build context

6. Strip debug symbols:
   Go: -ldflags="-w -s"
   C/C++: strip binary

7. Compress assets:
   Use gzip for static files and compress images
```
**Q5: What is the difference between CMD and ENTRYPOINT?**

A (key points):
```text
CMD:
- Defines the container’s default command
- Can be overridden at runtime: docker run image_name custom_cmd
- A Dockerfile can contain multiple CMD instructions, but only the last takes effect

ENTRYPOINT:
- Defines the executable the container runs
- Runtime arguments are appended to the entry point without replacing it
- Works in conjunction with CMD

Recommended usage:
ENTRYPOINT ["python", "app.py"]
CMD ["--port", "8000"]

# Running docker run image --debug executes:
# python app.py --debug
```

#### Networking and Storage Questions

**Q6: How do Docker network drivers differ?**

A (key points):
```text
Bridge (default):
- Containers communicate through a virtual bridge
- Supports port mapping
- Provides good isolation and moderate performance

Host:
- Uses the host’s network stack
- Offers the best performance and the least isolation
- Maps container ports directly to the host

Overlay:
- Uses VXLAN for cross-host communication
- Docker overlay networks use UDP port 4789 for data traffic by default
- Standard in Swarm. Kubernetes typically uses CNI plugins for cross-host networking
- Offers slightly lower performance and supports distributed deployments

macvlan:
- Assigns a MAC address to each container
- Makes containers appear as physical machines and provides good performance
- Used to integrate containers with physical networks

None:
- No networking, complete isolation
```
**Q7: What is the difference between a volume and a bind mount?**

A (key points):
```text
Volume:
- Managed by Docker and stored in /var/lib/docker/volumes/
- Works across platforms and provides good isolation
- Extensible through drivers
- Recommended for production

Bind mount:
- Managed on the host and can reside anywhere
- Limited cross-platform compatibility
- Offers good performance and suits development environments
- Complex permission management

tmpfs:
- In-memory file system with no persistent storage
- Used for temporary files and sensitive data
- Offers the best performance, but data is lost on restart
```

#### Security and Production Questions

**Q8: How can you improve Docker security?**

A (key points):
```text
Image security:
- Use official images or images from trusted sources
- Scan regularly for vulnerabilities (Trivy/Grype)
- Verify image signatures (Cosign)
- Generate and manage SBOMs

Running containers:
- Run as a non-root user
- Use a read-only file system
- Restrict Linux capabilities
- Use AppArmor or SELinux

Host security:
- Enable TLS authentication for the API
- Do not expose /var/run/docker.sock
- Use rootless containers
- Update Docker regularly

Network security:
- Use custom networks for isolation
- Configure network policies
- Restrict inbound and outbound traffic
```
**Q9: How do you diagnose and resolve an out-of-memory (OOM) kill in a container?**

A (key points):
```text
Diagnosis:
1. Check whether the OOM killer terminated the container:
   docker inspect <container> | grep OOMKilled

2. Check the host logs:
   dmesg | grep -i oom
   journalctl -u docker | grep -i oom

3. Monitor memory usage:
   docker stats <container>
   docker exec <container> ps aux --sort=-%mem

Solutions:
1. Raise the memory limit:
   docker update -m 2g <container>

2. Check for memory leaks:
   Use memory profiling tools (heapdump, pprof)

3. Optimize the application:
   - Run garbage collection more frequently
   - Reduce cache size
   - Use the object pool pattern

4. Use swap space (as a last resort):
   docker run -m 512m --memory-swap 1g
```
**Q10: How do you integrate Docker into a CI/CD pipeline?**

A (key points):
```text
Build stage:
- Triggers: Push / PR events
- Build the image: docker build
- Tag the image with the Git SHA and version number
- Scan for vulnerabilities with Trivy
- Sign the image with Cosign

Storage stage:
- Push the image to a registry: docker push
- Save the SBOM and scan reports

Deployment stage:
- Verify the image signature
- Retrieve the image digest
- Update the deployment configuration
- Trigger the GitOps workflow

Monitoring stage:
- Collect application logs
- Monitor performance metrics
- Alert on anomalies

Example workflow:
1. GitHub Actions / GitLab CI listens for push events
2. Run unit tests
3. Build the Docker image
4. Push to Docker Hub / ECR
5. Trigger automatic deployment through ArgoCD / Flux
6. Monitor deployment status
```

### Learning Progress Tracker Template

```markdown
# Docker Learning Progress Tracker

## Stage 1: Getting Started (Target: 2 Weeks)
- [ ] Complete Chapters 1–3 (6 hours)
- [ ] Complete the basic command exercises (10 hours)
- [ ] Run an official image
- [ ] Create and push your first image to Docker Hub
- [ ] Progress: ___%

## Stage 2: Core Development Skills (Target: 4–6 Weeks)
- [ ] Complete Chapters 4–11 (15 hours)
- [ ] Complete 3 projects that apply Dockerfile best practices
- [ ] Master Docker Compose (5 projects)
- [ ] Study data management and networking (8 hours)
- [ ] Progress: ___%

## Stage 3: Production Optimization (Target: 6–12 Weeks)
- [ ] Complete Chapters 12–21 (25 hours)
- [ ] Scan images for vulnerabilities and sign them
- [ ] Set up a complete monitoring stack
- [ ] Configure a CI/CD pipeline
- [ ] Learn Kubernetes fundamentals (30 hours)
- [ ] Progress: ___%

## Stage 4: Developing Expertise (Target: 12+ Weeks)
- [ ] Master advanced Kubernetes features
- [ ] Study service meshes
- [ ] Research implementation internals
- [ ] Contribute to open source projects
- [ ] Progress: ___%

## Certification Goals
- [ ] Docker DCA certification
- [ ] CKA certification
- [ ] CKAD certification

## Hands-On Project Checklist
- [ ] Containerize a Python web application
- [ ] Build Node.js microservices
- [ ] Containerize a database
- [ ] Build a complete microservices architecture
- [ ] Set up a monitoring and logging system
- [ ] Implement a CI/CD pipeline
```

### Quick Reference

**Common commands:**

```bash
# Image management
docker build -t image:tag .              # Build an image
docker images                             # List images
docker rmi image:tag                      # Remove an image
docker tag source:tag target:tag          # Tag an image
docker push registry/image:tag            # Push an image
docker pull image:tag                     # Pull an image
docker history image:tag                  # View image history
docker inspect image:tag                  # View image details

# Container management
docker run [OPTIONS] image                # Run a container
docker ps [-a]                            # List containers
docker stop/start/restart container       # Manage the container lifecycle
docker rm container                       # Remove a container
docker logs [-f] container                # View logs
docker exec -it container cmd             # Enter a container
docker inspect container                  # View container details
docker stats [container]                  # View resource usage

# Network management
docker network ls                         # List networks
docker network create name                # Create a network
docker network connect/disconnect         # Connect to/disconnect from a network
docker network inspect name               # View network details

# Volume management
docker volume ls                          # List volumes
docker volume create name                 # Create a volume
docker volume rm name                     # Remove a volume
docker volume inspect name                # View volume details

# Docker Compose
docker compose up [-d]                    # Start services
docker compose down                       # Stop services
docker compose ps                         # List services
docker compose logs [-f] [service]        # View logs
docker compose exec service cmd           # Run a command in a service
docker compose build                      # Build service images
```
