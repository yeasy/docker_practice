## Chapter Summary

This chapter covered three aspects of container observability:

* **Metrics monitoring**: Collecting, storing, and visualizing metrics, primarily with Prometheus and Grafana.
* **Log management**: Using EFK/ELK to collect, search, and analyze container logs centrally.
* **Performance optimization and troubleshooting**: Using the data collected to set resource limits, identify bottlenecks, and troubleshoot production issues.

In production, treat observability as a continuous cycle: **Collection -> Storage -> Visualization -> Alerting -> Troubleshooting -> Capacity Management**.

## Further Reading: Docker Logging Drivers

Docker provides several logging drivers that forward logs from a container's standard output to different backends.

Common logging drivers include:

* `json-file`: The default driver. Writes logs to local files in JSON format.
* `syslog`: Forwards logs to a syslog server.
* `journald`: Writes logs to the systemd journal.
* `fluentd`: Forwards logs to a Fluentd collector.
* `gelf`: Sends logs to backends that support the GELF protocol, such as Graylog.
* `awslogs`: Sends logs to Amazon CloudWatch Logs.

In production, whichever driver you use, define log retention periods, storage limits, and delivery reliability requirements. This helps prevent logs from filling the disk or getting lost during network disruptions.

## Comparing and Choosing Logging Platforms

A logging platform typically includes components for collection, processing, storage, querying, and visualization. Common options include:

* **EFK/ELK**: Elasticsearch + Fluentd/Logstash + Kibana. Well suited to full-text search and structured queries.
* **Loki + Grafana**: Stores logs much like metrics. It may be easier to deploy and less expensive to run, but its query capabilities and workflows differ.

Consider the following when choosing a platform:

* **Write load and backpressure**: When storage slows down, does the collector buffer logs, write them to disk, or retry delivery? Can this affect the application?
* **Capacity management**: Does the platform support daily or size-based rollover, retention policies, and index lifecycle management (ILM)?
* **Security and compliance**: Authentication, TLS, auditing, and masking of sensitive fields.
* **Ease of operation**: Upgrade strategies, backup and recovery, and whether the platform provides all the metrics needed for alerting.

## Predeployment Checklist

Use this checklist to see whether your setup meets the minimum requirements for production:

* The Prometheus data directory uses persistent storage, and a reasonable retention period is in place.
* All Prometheus targets are `UP`, and key queries return CPU, memory, and container metrics.
* Grafana dashboards have been imported and let you drill down to individual instances and containers. The default account credentials have been changed.
* At least one critical alert reaches its configured receiver through Alertmanager. Alert delivery and inhibition have both been verified.
* The Elasticsearch data directory uses persistent storage, and policies specify log retention periods and storage limits.
* Kibana can retrieve the latest logs. If the UI fails, you can use the Elasticsearch API to verify that logs have been indexed.
* Observability components are not directly exposed to the public internet. Access requires authentication or is restricted to an internal network.
---

> 📝 **Found an error or have a suggestion?** Submit an [Issue](https://github.com/yeasy/docker_practice/issues) or [PR](https://github.com/yeasy/docker_practice/pulls).
