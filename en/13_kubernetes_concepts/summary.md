## Chapter Summary

Kubernetes is currently the most widely used container orchestration platform. Its declarative management model and extensive APIs provide a solid foundation for running containerized applications at scale.

| Concept | Key Points |
|------|------|
| **Pod** | The smallest scheduling unit. Contains a group of containers that share networking and storage |
| **Deployment** | Manages sets of Pod replicas for stateless applications and supports rolling updates and rollbacks |
| **StatefulSet** | Manages stateful applications and provides stable network identities and persistent storage |
| **DaemonSet** | Ensures that each node runs a copy of a Pod. Useful for logging, monitoring, and similar tasks |
| **Job/CronJob** | Runs one-time or scheduled tasks and ensures that they complete successfully |
| **Service** | Provides a stable network endpoint and load balancing for Pods |
| **Namespace** | Isolates resources and supports multitenancy |
| **ConfigMap/Secret** | Manages configuration and sensitive information |
| **Master Node** | Runs the API Server, Scheduler, and Controller Manager |
| **Worker Node** | Runs kubelet, kube-proxy, and the container runtime |

### Further Reading

- [Deploying Kubernetes](../14_kubernetes_setup/README.md) — Set up a Kubernetes cluster
- [Etcd](../15_etcd/README.md) — The distributed data store Kubernetes uses
- [Under the Hood](../12_implementation/README.md) — How container technology works
---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
