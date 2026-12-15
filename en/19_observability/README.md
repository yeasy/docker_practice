# Chapter 19 Container Monitoring and Logging

Once you deploy a containerized application in production, you need real-time visibility into container status and application logs. This chapter focuses on Docker and Compose. It covers practical approaches to container monitoring and log management and shows how to set up and verify a basic end-to-end system.

Kubernetes deployments typically use different observability pipelines and components, such as Prometheus Operator and DaemonSets for log collection. This chapter offers migration tips at key points but does not cover Kubernetes in full.

We’ll focus on the following topics:

- **Container monitoring**: How to collect and display container performance metrics, primarily with Prometheus.
- **Log management**: How to build a centralized log collection platform using the ELK stack (Elasticsearch, Logstash, Kibana) as an example.

To help you put these techniques to use in production, this chapter also covers the essentials of an end-to-end setup:

* How to verify key metrics and logs
* How to troubleshoot common problems
* A basic end-to-end alerting pipeline (Prometheus -> Alertmanager -> receiver)
* Basic practices for managing log storage capacity

## Chapter Contents

* [Monitoring with Prometheus](19.1_prometheus.md)
  * Container monitoring basics, metric collection, and alert configuration.

* [Log Management with ELK](19.2_elk.md)
  * Centralized log collection, storage, and search.

* [Performance Optimization](19.3_performance_optimization.md)
  * Techniques for optimizing container and application performance.
