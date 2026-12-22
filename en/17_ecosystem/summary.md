## Summary

**Images and runtimes follow common OCI specifications, so you can combine different tools as needed without replacing your existing images.**

| Project | Purpose | Key Points |
|------|------|------|
| **Fedora CoreOS** | Container operating system | Configured by Ignition on first boot, then updated automatically; supports rollback |
| **Podman** | Runs and manages containers | No daemon; supports rootless mode and Pods; integrates with systemd through Quadlet |
| **Buildah** | Builds images | Supports Dockerfiles and step-by-step builds with shell scripts |
| **Skopeo** | Inspects and copies images | Works directly with registries; use `--all` to copy multi-platform images |
| **containerd** | Manages the container lifecycle | Underlies Docker Engine; Kubernetes can also use it directly through CRI |
| **Kata Containers and gVisor** | Strengthen isolation | Use lightweight virtual machines and a user-space kernel, respectively; suited to untrusted code |
| **Wasm** | A new type of workload | Complements Linux containers and runs through a containerd shim; Docker Desktop’s built-in support is deprecated |

### Further Reading

- [Underlying Implementation](../12_implementation/README.md): The kernel foundations of container technology
- [Security](../18_security/README.md): Container security practices

---

> 📝 **Found an error or have a suggestion?** Please open an [Issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
