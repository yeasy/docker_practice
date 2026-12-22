# Chapter 18. Security

This chapter covers Docker’s security mechanisms and explains how to harden the daemon, containers, and images.

## The Fundamentals of Container Security

Containers share the host kernel, so they are less isolated than virtual machines, which have their own kernels. Restricting a container therefore takes a combination of mechanisms.

```mermaid
flowchart LR
    subgraph VM ["Virtual machine security model:<br/>Separate kernel (higher resource cost)"]
        direction TB
        Guest["Guest OS"]
        Hyper["Hypervisor<br/>&lt;-- Isolation boundary"]
        Host["Host OS"]
        Guest --> Hyper --> Host
    end

    subgraph Container ["Container security model:<br/>Process isolation (lightweight but requires hardening)"]
        direction TB
        Proc["Container processes<br/>(shared kernel)"]
        Mech["Kernel mechanisms &lt;-- Isolation boundary<br/>Namespace / Cgroups<br/>Capabilities / Seccomp"]
        Proc --> Mech
    end
```

## Chapter Overview

* [Kernel Namespaces](18.1_kernel_ns.md)
  * What namespaces do and do not protect, recent container escape vulnerabilities, and how to configure user namespaces.

* [Control Groups](18.2_control_group.md)
  * Using cgroups to limit resource usage and prevent resource exhaustion attacks.

* [Protecting the Docker Daemon](18.3_daemon_sec.md)
  * Access control for the API and socket, Rootless mode, and authorization plugins.

* [Linux Capabilities](18.4_kernel_capability.md)
  * Fine-grained control of container privileges with Linux capabilities.

* [Other Security Features](18.5_other_feature.md)
  * System call filtering (Seccomp) and mandatory access control (AppArmor / SELinux).

* [Image Security](18.6_image_security.md)
  * Vulnerability scanning, SBOMs, signature verification, and CI/CD integration.

## Security Checklist

Check the following before deployment:

| Item | Command or Method |
|--------|----------|
| Vulnerability scanning | Use `trivy image` or `docker scout cves` |
| Non-root execution | Check `USER` in the Dockerfile or the `--user` option |
| Resource limits | Check the `-m`, `--cpus`, and `--pids-limit` options |
| Read-only filesystem | Check for `--read-only` |
| Unprivileged mode | Verify that `--privileged` is absent |
| Minimum capabilities | Check for `--cap-drop ALL` and any added capabilities |
| No privilege escalation | Check for `--security-opt no-new-privileges` |
| Docker socket | Verify that `/var/run/docker.sock` is not mounted |
| Network isolation | Review the container’s networks and published ports. See [9.6 Network Isolation](../09_network/9.6_network_isolation.md) |
| Sensitive information | Verify that images and environment variables contain no plaintext passwords |
