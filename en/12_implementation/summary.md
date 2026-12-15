## Chapter Summary

This chapter examined Docker's underlying implementation in detail, focusing on three core technologies: namespaces, control groups, and union file systems.

| Technology | Purpose | Key Points |
|------|------|------|
| **Namespace** | Resource isolation | Docker enables PID, NET, MNT, UTS, and IPC namespaces by default, plus the Cgroup namespace on cgroup v2 hosts. The USER namespace is **not** enabled by default. Docker does not use the Time namespace. |
| **Cgroups** | Resource limits | Limit CPU, memory, disk I/O, and process counts. |
| **Union FS** | Layered storage | Image layers and copy-on-write are central to this model. New Engine 29 installations use the containerd image store by default. The primary fallback under the classic graph driver architecture is overlay2. |

| Namespace | What It Isolates | How It Works |
|-----------|---------|-----------|
| PID | Process IDs | The container has its own process tree. |
| NET | Networking | The container has its own IP address and ports. |
| MNT | File system | The container has its own root directory. |
| UTS | Hostname | The container has its own hostname. |
| IPC | Interprocess communication | IPC resources are isolated between containers. |
| USER | User IDs | Container root ≠ host root only when `userns-remap` is enabled. **Disabled by default.** |

| Resource | Limit Option | Example |
|------|---------|------|
| **Memory** | `-m` | `-m 512m` |
| **CPU core count** | `--cpus` | `--cpus=1.5` |
| **CPU affinity** | `--cpuset-cpus` | `--cpuset-cpus="0,1"` |
| **Disk I/O** | `--device-write-bps` | `--device-write-bps /dev/sda:10mb` |
| **Process count** | `--pids-limit` | `--pids-limit=100` |

### Further Reading

- [Namespaces](12.2_namespace.md): How resource isolation works in detail
- [Control Groups (Cgroups)](12.3_cgroups.md): How resource limits work
- [Union File Systems](12.4_ufs.md): How layered storage works
- [Security](../18_security/README.md): Container security practices
- [Images](../02_basic_concept/2.1_image.md): Understanding image layers
- [Containers](../02_basic_concept/2.2_container.md): The container storage layer
- [Building Images](../04_image/4.5_build.md): How Dockerfile instructions create layers
---

> 📝 **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
