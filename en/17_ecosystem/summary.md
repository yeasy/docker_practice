## Chapter Summary

Docker is one of several options in the container ecosystem. Understanding the alternatives helps you choose the right technology for each use case.

| Project | Role | Features |
|------|------|------|
| **Fedora CoreOS** | Container-focused operating system | Automatic updates, immutable infrastructure, purpose-built for running containers |
| **Podman** | Container management engine | Daemonless operation, Docker CLI compatibility, rootless mode, native Pod support |
| **Buildah** | Image build tool | Daemonless operation, flexible scripted builds |
| **Skopeo** | Image registry management | Remote image inspection without pulling images, seamless transfers across registries and formats |
| **containerd** | Core low-level runtime | Stable, efficient, CRI-compliant, and one of Docker’s foundations |
| **Secure containers** | Sandboxed execution with strong isolation | Very high security through lightweight VMs (Kata) or a user-space kernel (gVisor) that prevent container escapes |
| **Wasm** | Emerging workload type | A new approach to back-end architecture with tiny packages, extremely fast cold starts, cross-platform portability, and fine-grained sandboxing |

### Podman vs Docker

The main differences between the two are:

| Feature | Docker | Podman |
|--------|--------|--------|
| **Daemon** | Requires dockerd | No daemon required |
| **Privileges** | Requires root by default | Native rootless support |
| **CLI compatibility** | - | Compatible with Docker commands |
| **Pod support** | Unsupported | Native Pod support |
| **Compose** | docker compose | podman-compose or compatibility mode |

### Further Reading

- [Underlying Implementation](../12_implementation/README.md): The kernel foundations of container technology
- [Security](../18_security/README.md): Container security practices
---

> 📝 **Found an error or have a suggestion?** Please open an [Issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
