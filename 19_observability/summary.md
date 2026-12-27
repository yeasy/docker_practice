## 本章小结

**可观测性系统应能发现问题、发出告警并帮助定位原因，其自身的数据保留、存储容量和访问权限也需要管理。**

* **指标监控**：Prometheus 抓取 node-exporter 和 cAdvisor 的指标，Grafana 负责展示，Alertmanager 负责发送告警。
* **日志管理**：Fluentd 接收 Docker 日志驱动转发的日志并写入 Elasticsearch，再通过 Kibana 查询；本例的索引模板只对新建且匹配 `docker-*` 的索引应用 ILM 删除策略，已有索引需另行处理。
* **性能诊断**：先根据指标区分内存、CPU 和网络问题，再调整资源限制或修改应用。

### 上线前检查清单

* Prometheus、Grafana 和 Elasticsearch 的数据目录已持久化，指标和日志都设置了保留期。
* Prometheus 的抓取目标全部为 `UP`，能查询到带容器名称的指标。
* 至少有一条告警经 Alertmanager 送达接收端，并经过实际触发验证。
* Kibana 能查询到最新日志；界面异常时，可以直接用 Elasticsearch API 核对。
* 各组件的端口未暴露到公网，并已启用认证。
* 未集中采集日志的容器使用了带轮转的日志驱动。

---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
