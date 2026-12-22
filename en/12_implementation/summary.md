## Summary

In Docker, dockerd receives requests, and containerd and the shim call runc to create containers. Isolation, resource limits, and layered storage rely on the following kernel mechanisms:

| Technology | Purpose | Key Points |
|------|------|------|
| **Namespace** | Resource isolation | Docker creates PID, NET, MNT, UTS, and IPC namespaces by default, plus Cgroup on cgroup v2 hosts and, since Engine 29.5, Time on kernels that support it. The USER namespace is **not** enabled by default. |
| **Cgroups** | Resource limits | Limit CPU, memory, disk I/O, and process counts. No limits are set by default. |
| **Union FS** | Layered storage | Read-only image layers sit beneath a writable container layer, with copy-on-write for changes. New Engine 29 installations use the containerd image store by default. Upgraded installations keep using overlay2. |

| Namespace | What It Isolates | How It Works |
|-----------|---------|-----------|
| PID | Process IDs | The container has its own process tree. |
| NET | Networking | The container has its own IP address and ports. A veth pair connects it to the bridge on bridge networks. |
| MNT | File system | The container has its own root directory. |
| UTS | Hostname | The container has its own hostname. |
| IPC | Interprocess communication | IPC resources are isolated between containers. |
| USER | User IDs | With `userns-remap` enabled, container root maps to an unprivileged user on the host. |

| Resource | Limit Option | Example |
|------|---------|------|
| **Memory** | `-m` | `-m 512m` |
| **CPU usage limit** | `--cpus` | `--cpus=1.5` |
| **CPU affinity** | `--cpuset-cpus` | `--cpuset-cpus="0,1"` |
| **Disk I/O** | `--device-write-bps` | `--device-write-bps /dev/sda:10mb` |
| **Process count** | `--pids-limit` | `--pids-limit=100` |

### Further Reading

- [Security](../18_security/README.md): Container security practices
- [Images](../02_basic_concept/2.1_image.md): Understanding image layers
- [Containers](../02_basic_concept/2.2_container.md): The container storage layer
- [Building Images](../04_image/4.5_build.md): How Dockerfile instructions create layers
---

> 📝 **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
