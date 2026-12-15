## Summary

The installation method depends on the platform and whether Docker will run in development or production.

| Platform | Recommended Method | Notes |
|------|---------|------|
| **Ubuntu/Debian** | Official APT repository | Best overall support and the preferred choice |
| **CentOS/Fedora** | Official DNF/YUM repository | Verify firewall compatibility with `iptables` |
| **macOS** | Docker Desktop | Graphical installer with Compose included by default |
| **Windows 10/11** | Docker Desktop (WSL 2 or Hyper-V) | Choose a backend based on hardware capabilities and organizational policies |
| **Raspberry Pi** | Official APT repository or Debian `arm64` installation | 32-bit systems no longer receive new major releases starting with v29 |
| **Offline environments** | Local RPM packages or a local repository | Suitable for servers without internet access |

### Verify the Installation

After installation, run the following commands to verify that Docker works correctly:

```bash
$ docker version
$ docker run --rm hello-world
```

### Further Reading

- [Registry Mirrors](3.9_mirror.md): Speed up image pulls in China
- [Enable Experimental Features](3.10_experimental.md): Try the latest features
- [Docker Hub](../06_repository/6.1_dockerhub.md): The official image registry
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
