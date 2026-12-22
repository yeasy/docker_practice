# Chapter 12. How Docker Works

Linux containers rely on namespaces, control groups, layered file systems, and standard container formats.

A traditional virtual machine runs its own operating system on virtual hardware provided by a hypervisor. The hypervisor isolates guests and limits their resources. Even when both host and guest run Linux, each runs a separate kernel, which gives strong isolation at a higher resource cost.

Linux containers share the host kernel. The operating system must therefore control which resources each process can see and how much of each resource it can use.

**Namespaces** give groups of processes distinct views of resources such as mounts, network interfaces, process IDs, user IDs, and interprocess communication (IPC) objects. **Control groups (cgroups)** account for and limit resources such as CPU time, memory, and disk I/O. These mechanisms let applications run in separate environments without starting a separate kernel for each one.

## In This Chapter

* [Architecture](12.1_arch.md)
* [Namespaces](12.2_namespace.md)
* [Control Groups](12.3_cgroups.md)
* [Union File Systems](12.4_ufs.md)
* [Container Formats](12.5_container_format.md)
* [Networking](12.6_network.md)
