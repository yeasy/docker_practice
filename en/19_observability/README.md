# Chapter 19. Monitoring and Logging

Containers can be recreated at any time, and logs and state kept only inside a container are lost with it. This chapter shows how to collect metrics and logs centrally in Docker and Compose environments, and how to use them for alerting and performance troubleshooting. Kubernetes deployments usually use Prometheus Operator and log collectors deployed as DaemonSets, which this chapter does not cover.

## Chapter Contents

* [19.1 Prometheus](19.1_prometheus.md)
  * Collect and display metrics with Prometheus, Grafana, node-exporter, and cAdvisor, and send alerts with Alertmanager.

* [19.2 The EFK Logging Stack](19.2_elk.md)
  * Collect and search logs with Fluentd, Elasticsearch, and Kibana, and delete expired indices automatically.

* [19.3 Performance Tuning and Troubleshooting](19.3_performance_optimization.md)
  * Use metrics and command-line tools to diagnose OOM events, CPU throttling, and network problems, and reduce image size.
