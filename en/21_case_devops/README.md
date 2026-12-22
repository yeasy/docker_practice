# Chapter 21. DevOps in Practice

DevOps emphasizes collaboration between development and operations and automates building, testing, and deployment. A continuous integration and continuous deployment (CI/CD) pipeline runs these steps, and the Docker image is what passes through it: the image verified in staging is the one that goes to production.

This chapter begins with GitLab CI, following a change from commit to deployment. It then covers how to configure GitHub Actions and Drone and how to use containerized development environments in an IDE. It ends with complete examples for Go, Rust, databases, and microservices.

## Version Notes

- GitHub Actions examples use major version tags, such as `actions/checkout@v7`. Production pipelines should pin actions to full commit SHAs, as explained in Section 21.2.3.
- Language and base images use minor version tags, such as `golang:1.27-alpine`, `rust:1.100-alpine`, and `alpine:3.24`. Database images use major version tags, such as `postgres:18-alpine` and `redis:8-alpine`.
- In production, pin a specific version and its digest, and update them regularly to get security fixes.

## Chapter Guide

* [An End-to-End DevOps Workflow](21.1_devops_workflow.md) — Test, build, and deploy with GitLab CI
* [GitHub Actions](21.2_github_actions.md) — Build images and push them to a registry
* [Drone](21.3_drone.md) — Deploy Drone and run your first pipeline
* [A Drone Example](21.4_drone_demo.md) — Use the accompanying example files
* [Using Docker in an IDE](21.5_ide.md) — Run a development container with Compose
* [Visual Studio Code](21.6_vsCode.md) — Configure Dev Containers
* [Practical Examples](21.7_practical_examples.md) — Dockerfiles and Compose files for Go, Rust, databases, and microservices
* [Summary](summary.md)
