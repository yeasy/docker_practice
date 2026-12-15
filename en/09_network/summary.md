## Summary

This chapter covered the following aspects of Docker network configuration.

| Concept | Key Points |
|------|------|
| **DNS configuration** | User-defined networks support embedded DNS for resolving container names. |
| **Network types** | bridge (default), host, none, overlay, macvlan, ipvlan |
| **User-defined networks** | Recommended for DNS resolution by container name and better isolation. |
| **Container communication** | Containers on the same user-defined network can communicate directly by name. |
| **Port mapping** | `-p host_port:container_port` makes a service accessible externally. |
| **Network isolation** | Docker isolates separate networks by default for better security. |
| **--link** | Deprecated. Use user-defined networks instead. |

### Further Reading

- [Configuring DNS](9.1_dns.md) covers custom DNS settings.
- [Network Types](9.2_network_types.md) covers bridge, host, none, and other network modes.
- [User-Defined Networks](9.3_custom_network.md) explains how to create and manage user-defined networks.
- [Container Communication](9.4_container_linking.md) describes how containers communicate.
- [Port Mapping](9.5_port_mapping.md) covers advanced port configuration.
- [Network Isolation](9.6_network_isolation.md) covers network security and isolation strategies.
- [The EXPOSE Instruction](../07_dockerfile/7.9_expose.md) explains how to declare ports in a Dockerfile.
- [Compose Networking](../11_compose/11.5_compose_file.md) covers network configuration in Compose.
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
