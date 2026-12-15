## Chapter Summary

Docker security depends on multiple layers of isolation working together and on users following best practices. This chapter covered the following key areas of security:

| Area | Key Measures |
|------|---------|
| **Kernel isolation** | Use namespaces to isolate processes, networks, and file systems, and cgroups to limit resource usage |
| **Privilege management** | Run as a non-root user, minimize capabilities with `--cap-drop ALL`, and make the root file system read-only with `--read-only` |
| **Image security** | Use trusted base images, scan regularly for vulnerabilities (Trivy / Snyk), and enable signature verification through Sigstore, Notation, or the registry’s built-in support. Migrate away from DCT in legacy deployments |
| **Runtime protection** | Filter system calls with seccomp and enforce mandatory access control with AppArmor / SELinux |
| **Network isolation** | Use custom bridge networks to isolate container traffic and restrict container access to the host network |

Overall, Docker containers are quite secure, especially when processes inside them run without root privileges.

You can further improve security with tools such as [AppArmor](https://docs.docker.com/engine/security/apparmor/), [seccomp](https://docs.docker.com/engine/security/seccomp/), SELinux, and GRSEC. You can even implement more sophisticated security mechanisms in the kernel yourself.
---

> 📝 **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
