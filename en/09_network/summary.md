## Summary

This chapter covered network types, name resolution, port publishing, and isolation.

| Concept | Key Points |
|------|------|
| **DNS configuration** | User-defined networks resolve container names through embedded DNS. The default bridge network does not. |
| **Network types** | bridge (default), host, none, overlay, macvlan, ipvlan |
| **User-defined networks** | Recommended. Each has its own settings, and containers can connect or disconnect at any time. |
| **Container communication** | Containers on the same user-defined network reach one another by name without publishing ports. |
| **Port mapping** | `-p host_port:container_port` listens on all addresses by default. Bind local services to `127.0.0.1`. |
| **Firewalls** | ufw does not restrict published ports. Limit sources in the `DOCKER-USER` chain. |
| **Network isolation** | Bridge networks are isolated from one another by default. A container can join several networks. |
| **Overlay networks** | Connect containers across hosts over VXLAN. They require Swarm, and data is not encrypted by default. |
| **--link** | Deprecated on the default bridge network. Use user-defined networks instead. |

### Further Reading

- [Configuring DNS](9.1_dns.md) covers custom DNS settings.
- [Network Types](9.2_network_types.md) covers bridge, host, none, and other network modes.
- [User-Defined Networks](9.3_custom_network.md) explains how to create and manage user-defined networks.
- [Container Communication](9.4_container_linking.md) describes how containers communicate.
- [Publishing Ports](9.5_port_mapping.md) covers port publishing and firewalls.
- [Network Isolation](9.6_network_isolation.md) covers dividing networks and communicating across them.
- [Advanced Networking](9.7_advanced_networking.md) covers overlay networks and service discovery in Compose.
- [The EXPOSE Instruction](../07_dockerfile/7.9_expose.md) explains how to declare ports in a Dockerfile.
- [Compose Networking](../11_compose/11.5_compose_file.md) covers network configuration in Compose.
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
