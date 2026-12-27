## Summary

| Platform | Recommended Method | Notes |
|------|---------|------|
| **Ubuntu/Debian** | Docker’s official APT repository | First remove conflicting packages supplied by the distribution |
| **Fedora, CentOS Stream, Rocky Linux, AlmaLinux** | Docker’s official RPM repository | Each distribution has its own repository address, and you must start the service after installation |
| **Raspberry Pi** | Docker’s Debian repository | Use `arm64` on 64-bit systems and `armhf` on 32-bit ARMv7 systems |
| **Offline environments** | Local RPM packages or a local repository | The connected machine and the target must have the same distribution, release, and architecture |
| **macOS** | Docker Desktop | Larger businesses and government entities need a paid subscription |
| **Windows 10/11** | Docker Desktop (WSL 2 by default) | Same license terms as on macOS |

On Linux, ports published by Docker can bypass `ufw` and `firewalld` rules. Bind ports intended for local use to the loopback address. Membership in the `docker` group grants root-level privileges. Limit it to users who need those privileges.

### Verify the Installation

```bash
$ docker version
$ docker run --rm hello-world
```

### Further Reading

- [Registry Mirrors](3.9_mirror.md): Speed up image pulls in China
- [Enabling Experimental Features](3.10_experimental.md): Turn on the daemon’s experimental features
- [Docker Hub](../06_repository/6.1_dockerhub.md): The official image registry
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
