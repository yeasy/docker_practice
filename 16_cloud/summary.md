## 本章小结

**选择云上容器服务时，先确定是否需要 Kubernetes，再确定由谁管理节点。**

* **服务类型**：托管 Kubernetes 由云厂商维护控制平面；容器实例服务不需要管理服务器；镜像仓库负责存储镜像并控制访问。
* **腾讯云与阿里云**：基本流程都是推送镜像、创建拉取凭证，再部署应用。TCR 和 ACR 的个人版不提供 SLA，生产环境应使用企业版。
* **亚马逊云**：EKS 和 ECS 负责编排，Fargate 提供免管理的计算资源，ECR 存储镜像。
* **多云部署**：灾备、多活和混合云的成本与复杂度不同，应根据可接受的中断时间和数据丢失量选择。

---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
