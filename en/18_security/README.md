# Chapter 18 Security

Container security is a central concern in production deployments. This chapter covers Docker’s security mechanisms and best practices.

## The Fundamentals of Container Security

> **Key question**: Containers share the host kernel and provide weaker isolation than virtual machines. How do you balance convenience and security?

```mermaid
flowchart LR
    subgraph VM ["Virtual machine security model:<br/>Full isolation (performance overhead)"]
        direction TB
        Guest["Guest OS"]
        Hyper["Hypervisor<br/>&lt;-- Isolation boundary"]
        Host["Host OS"]
        Guest --> Hyper --> Host
    end

    subgraph Container ["Container security model:<br/>Process isolation (lightweight but requires hardening)"]
        direction TB
        Proc["Container processes<br/>(shared kernel)"]
        Mech["Namespace &lt;-- Isolation boundary<br/>Cgroups<br/>Capabilities"]
        Proc --> Mech
    end
```

## Chapter Overview

This chapter covers several layers of Docker security, from kernel isolation mechanisms to runtime protection and supply chain security.

* [Kernel Namespaces](18.1_kernel_ns.md)
  * The security implications of namespaces, user namespaces, and protection against privilege escalation.

* [Control Groups](18.2_control_group.md)
  * Using cgroups to limit container resource usage and prevent resource exhaustion attacks.

* [Securing the Docker Daemon](18.3_daemon_sec.md)
  * Secure Docker daemon configuration and network access control.

* [Kernel Capabilities](18.4_kernel_capability.md)
  * Fine-grained access control with Linux capabilities.

* [Other Security Features](18.5_other_feature.md)
  * System call filtering (Seccomp), mandatory access control (AppArmor / SELinux), and static vulnerability scanning of container images (Trivy).

* [Image Security](18.6_image_security.md)
  * Container image security scanning, vulnerability detection, SBOMs, and signature verification.

## Security Checklist

Check the following before deployment:

| Item | Command or Method |
|--------|----------|
| Vulnerability scanning | `docker scout cves` or `trivy` |
| Non-root execution | Check `USER` in the Dockerfile |
| Resource limits | Check the `-m` and `--cpus` options |
| Read-only filesystem | Check for `--read-only` |
| Unprivileged mode | Verify that `--privileged` is absent |
| Minimum capabilities | Check for `--cap-drop=all` |
| Network isolation | Review the network configuration |
| Sensitive information | Verify that no passwords are hardcoded |
