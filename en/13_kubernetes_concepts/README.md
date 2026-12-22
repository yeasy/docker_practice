# Chapter 13. Container Orchestration

Kubernetes is an open-source system for orchestrating containers across a cluster. Google originally developed it, and it runs in public clouds and private data centers. You describe how you want an application to run. Kubernetes schedules the work and manages the containers throughout their lifecycle.

The smallest unit Kubernetes schedules is a **Pod**. A Pod contains one or more containers that share a network namespace and an IP address. They can also share storage volumes.

For a web application, a `docker-compose.yml` file might describe both the application and the ports it exposes. In Kubernetes, a `Deployment` manages replicas of the application’s Pods. A `Service` gives clients a stable way to reach those Pods, and an `Ingress` or the Gateway API routes external HTTP traffic to a Service.

This chapter covers five topics.

* [Introduction](13.1_intro.md)
* [Core Concepts](13.2_concepts.md)
* [Architecture](13.3_design.md)
* [Advanced Features](13.4_advanced.md)
* [Hands-On Exercises](13.5_practice.md)
