## Summary

**An observability system should detect problems, send alerts, and help you find the cause. Its own data retention, storage capacity, and access permissions also need to be managed.**

* **Metrics**: Prometheus scrapes metrics from node-exporter and cAdvisor, Grafana displays them, and Alertmanager sends alerts.
* **Logs**: Fluentd receives logs from the Docker logging driver and writes them to Elasticsearch, where you can query them through Kibana. In this example, the index template applies the ILM deletion policy only to new indices matching `docker-*`. Existing indices need separate handling.
* **Performance troubleshooting**: Use metrics to tell memory, CPU, and network problems apart before adjusting resource limits or changing the application.

### Pre-Production Checklist

* The data directories of Prometheus, Grafana, and Elasticsearch are persistent, and retention periods are set for both metrics and logs.
* All Prometheus scrape targets are `UP`, and queries return metrics labeled with container names.
* At least one alert has been triggered as a test and reached its receiver through Alertmanager.
* Kibana shows the latest logs. If the interface has problems, you can check the data directly through the Elasticsearch API.
* No component exposes its ports to the public internet, and authentication is enabled.
* Containers whose logs are not collected centrally use a logging driver with rotation.

---

> 📝 **Found an error or have a suggestion?** Submit an [Issue](https://github.com/yeasy/docker_practice/issues) or [PR](https://github.com/yeasy/docker_practice/pulls).
