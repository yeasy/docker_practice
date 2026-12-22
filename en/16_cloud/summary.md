## Summary

**When choosing a cloud container service, first decide whether you need Kubernetes, and then decide who should manage the nodes.**

* **Service types**: With managed Kubernetes, the provider maintains the control plane. Container instance services have no servers to manage. Image registries store images and control access to them.
* **Tencent Cloud and Alibaba Cloud**: The basic workflow is the same: push an image, create pull credentials, and deploy the application. The Personal Editions of TCR and ACR have no SLA, so use the Enterprise Editions in production.
* **AWS**: EKS and ECS handle orchestration, Fargate provides compute capacity without servers to manage, and ECR stores images.
* **Multicloud deployment**: Disaster recovery, active-active, and hybrid cloud differ in cost and complexity. Choose based on how much downtime and data loss you can accept.

---

> 📝 **Found an error or have a suggestion?** Submit an [issue](https://github.com/yeasy/docker_practice/issues) or a [pull request](https://github.com/yeasy/docker_practice/pulls).
