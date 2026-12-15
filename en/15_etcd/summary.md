## Chapter Summary

etcd is the core storage component of Kubernetes. It provides reliable key-value storage and service discovery for distributed systems.

| Concept | Key Points |
|------|------|
| **Purpose** | A distributed key-value store for configuration management and service discovery |
| **Protocol** | Uses the Raft consensus algorithm to ensure strong data consistency |
| **API** | Provides gRPC and HTTP APIs |
| **Clusters** | An odd number of nodes (3 or 5) is recommended |
| **etcdctl** | A command-line management tool that supports put, get, del, watch, and other operations |
| **Security** | Supports TLS-encrypted communication and role-based access control (RBAC) |

### Further Reading

- [Container Orchestration Fundamentals](../13_kubernetes_concepts/README.md): How Kubernetes uses etcd
- [Deploying Kubernetes](../14_kubernetes_setup/README.md): Deploying etcd in a cluster
---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [pull request](https://github.com/yeasy/docker_practice/pulls).
