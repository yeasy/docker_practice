## Summary

**Production clusters are usually deployed with kubeadm or an established distribution. For local development and testing, use Docker Desktop, Kind, or K3s.**

| Deployment Method | Use Case | Key Features |
|---------|---------|------|
| **kubeadm + containerd** | Production environments | Official cluster deployment tool. You install the CNI plugin yourself |
| **kubeadm + Docker** | Maintaining legacy environments | Also requires cri-dockerd |
| **Docker Desktop** | Local development | Enabled in the settings, with single-node or multi-node clusters |
| **Kind** | Local testing and CI | Uses containers as nodes. Quick to create and delete |
| **K3s** | Edge computing and IoT | A single binary with low resource requirements |
| **Manual deployment** | Learning the fundamentals | Manages each component with systemd |

Once a cluster is running, use `kubectl` for everyday operations and Headlamp when you need a graphical interface.

### Further Reading

- [Container Orchestration Basics](../13_kubernetes_concepts/README.md): Core Kubernetes concepts
- [Graphical Management Tools](14.7_dashboard.md): Headlamp and guidance on migrating from the legacy Dashboard
- [kubectl](14.8_kubectl.md): A guide to the command-line tool
---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
