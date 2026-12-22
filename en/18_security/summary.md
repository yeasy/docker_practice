## Summary

Docker security relies on several layers working together. Any one of them can fail because of a vulnerability or a misconfiguration.

| Area | Key Measures |
|------|---------|
| **Kernel isolation** | Keep the kernel, Docker Engine, and runc up to date, limit resource usage with cgroups, and use `userns-remap` if your threat model calls for it |
| **Daemon** | Do not open unauthenticated TCP ports, use SSH or mutual TLS for remote access, do not mount `docker.sock` into containers, and evaluate Rootless mode first |
| **Container privileges** | Run as a non-root user, use `--cap-drop ALL` and add capabilities as needed, enable `no-new-privileges` and `--read-only`, and avoid `--privileged` |
| **Runtime protection** | Keep the default seccomp and AppArmor / SELinux restrictions, and start from the default profile when you customize them |
| **Network isolation** | Put unrelated applications on separate user-defined networks and publish only the ports you need |
| **Image security** | Pin the version and digest of base images, scan for vulnerabilities regularly, store SBOMs, sign images with Cosign or Notation, and verify the signatures at deployment |

To run untrusted code, consider gVisor or Kata Containers for stronger isolation.

---

> 📝 **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
