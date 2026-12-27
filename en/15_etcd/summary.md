## Summary

**etcd replicates key-value data across its members with the Raft algorithm, giving distributed systems strongly consistent configuration storage and service discovery.**

| Concept | Key Points |
|------|------|
| **Purpose** | A distributed key-value store. Kubernetes uses it to store cluster state |
| **Installation** | Use binaries, a Docker image, or Homebrew. Port `2379` serves clients, and port `2380` handles member traffic |
| **Clusters** | Configure 3 or 5 voting members. The cluster can accept writes only when more than half of its voting members are available |
| **Key space** | Flat, with no directories. Keys can be read by prefix |
| **etcdctl** | Accesses a running service: reads and writes keys, manages members, and saves snapshots |
| **etcdutl** | Works directly on data files: inspects and restores snapshots and defragments offline |
| **Security** | In production, enable TLS and client certificate authentication |

### Further Reading

- [Container Orchestration](../13_kubernetes_concepts/README.md): How Kubernetes uses etcd
- [Deploying Kubernetes](../14_kubernetes_setup/README.md): Tools such as kubeadm deploy etcd automatically
---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [pull request](https://github.com/yeasy/docker_practice/pulls).
