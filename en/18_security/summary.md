## Chapter Summary

Docker combines several layers of isolation. Their effectiveness depends on how each layer is configured.

| Area | Key Measures |
|------|---------|
| **Kernel isolation** | Use namespaces to isolate processes, networks, and file systems, and cgroups to limit resource usage |
| **Privilege management** | Run as a non-root user, minimize capabilities with `--cap-drop ALL`, and make the root file system read-only with `--read-only` |
| **Image security** | Use trusted base images, scan regularly for vulnerabilities (Trivy / Snyk), and enable signature verification through Sigstore, Notation, or the registry’s built-in support. Migrate away from DCT in legacy deployments |
| **Runtime protection** | Filter system calls with seccomp and enforce mandatory access control with AppArmor / SELinux |
| **Network isolation** | Use custom bridge networks to isolate container traffic and restrict container access to the host network |

Running container processes as a non-root user further limits the impact of a compromise.

Additional protections include [AppArmor](https://docs.docker.com/engine/security/apparmor/), [seccomp](https://docs.docker.com/engine/security/seccomp/), SELinux, and GRSEC. More specialized controls can also be implemented in the kernel.

---

> 📝 **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
