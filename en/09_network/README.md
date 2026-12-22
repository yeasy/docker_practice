# Chapter 9. Configuring Networks

This chapter explains how containers communicate with one another, with the host, and with external networks, and how to isolate them.

## Overview

On Linux, Docker creates the default `docker0` bridge at startup. Containers join it unless you specify a network.

```mermaid
graph TD
    subgraph Host [Host]
        eth0[Physical network interface eth0<br>192.168.1.100]
        docker0[docker0 bridge<br>172.17.0.1]

        subgraph Containers
            subgraph ContainerA [Container A]
                eth0_A[eth0<br>172.17.0.2]
            end
            subgraph ContainerB [Container B]
                eth0_B[eth0<br>172.17.0.3]
            end
        end

        eth0 <--> docker0
        docker0 <--> eth0_A
        docker0 <--> eth0_B
    end

    Internet((Internet)) <--> eth0
```

## Chapter Contents

* [DNS Configuration](9.1_dns.md)
* [Network Types](9.2_network_types.md)
* [Custom Networks](9.3_custom_network.md)
* [Connecting Containers](9.4_container_linking.md)
* [Publishing Ports](9.5_port_mapping.md)
* [Network Isolation](9.6_network_isolation.md)
* [Advanced Networking](9.7_advanced_networking.md)
