## Summary

**In Kubernetes, you declare the desired state of an application. The control plane schedules the work and maintains that state, and worker nodes run the containers.**

| Concept | Key Points |
|------|------|
| **Pod** | The smallest scheduling unit. Contains one or more containers that share networking and can share volumes |
| **Deployment** | Manages Pod replicas for stateless applications and supports rolling updates and rollbacks |
| **StatefulSet** | Manages stateful applications and provides stable network identities and persistent storage |
| **DaemonSet** | Runs one copy of a Pod on each node. Useful for logging, monitoring, and similar tasks |
| **Job/CronJob** | Runs one-time or scheduled tasks and retries failures up to a set limit |
| **Service** | Provides a stable network endpoint and load balancing for Pods |
| **Gateway API/Ingress** | Routes HTTP/HTTPS traffic by hostname and path. Use the Gateway API for new projects |
| **PV/PVC** | Lets data outlive the Pod that uses it |
| **Namespace** | Provides a scope for resource names. Isolates tenants when combined with RBAC, quotas, and network policies |
| **ConfigMap/Secret** | Manages configuration and sensitive information |
| **HPA** | Adjusts the number of Pods based on CPU or other metrics |
| **Pod Security Standards** | Restricts Pod privileges by namespace |
| **Helm** | Packages, installs, and rolls back applications as charts |
| **Control plane node** | Runs the API Server, Scheduler, and Controller Manager, and usually etcd |
| **Worker node** | Runs kubelet and the container runtime, and usually kube-proxy |

### Further Reading

- [Deploying Kubernetes](../14_kubernetes_setup/README.md) — Set up a Kubernetes cluster
- [Etcd](../15_etcd/README.md) — The distributed data store Kubernetes uses
- [Under the Hood](../12_implementation/README.md) — How container technology works
---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
