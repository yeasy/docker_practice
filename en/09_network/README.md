# Chapter 9. Configuring Networks

This chapter explains how containers communicate with one another, with the host, and with external networks, and how to isolate them.

## Overview

On Linux, Docker creates the default `docker0` bridge at startup. Containers join it unless you specify a network.

![Containers A and B connect to the docker0 bridge on the host through veth pairs. Internet traffic is forwarded by the host and leaves through the physical interface eth0](./_images/bridge-overview.svg)

## Chapter Contents

* [DNS Configuration](9.1_dns.md)
* [Network Types](9.2_network_types.md)
* [Custom Networks](9.3_custom_network.md)
* [Connecting Containers](9.4_container_linking.md)
* [Publishing Ports](9.5_port_mapping.md)
* [Network Isolation](9.6_network_isolation.md)
* [Advanced Networking](9.7_advanced_networking.md)
