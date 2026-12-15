# Chapter 21: Practical Examples—DevOps

## Version Notes

The examples in this chapter follow these versioning guidelines.

- **GitHub Actions** (such as `actions/checkout@v7`) use major-version tags to balance access to new features with stability.
- **Programming language images** (such as `golang:1.26-alpine` and `rust:1.95-alpine`) use minor-version tags to maintain API stability while receiving security updates.
- **Database images** (such as `postgres:16-alpine` and `redis:8-alpine`) use major-version tags to make it easy to pick up fixes and improvements.
- **Base images** (such as `alpine:3.21` and `debian:12`) use major- or minor-version tags and avoid `latest` to ensure reproducibility.
- Adjust versions to suit your project. Update production environments regularly to receive security patches.

## Introduction to DevOps

DevOps is a culture of software development and operations that emphasizes collaboration between development and operations teams and the use of automation. It aims to speed up software delivery while improving system stability and reliability through automation and process improvements. Docker, a leading containerization technology, has become an essential tool in modern DevOps workflows. By containerizing applications, development teams can “build once, run anywhere,” eliminating differences among development, test, and production environments and greatly simplifying deployment.

## Docker’s Role in DevOps

Docker serves several key functions in DevOps workflows. First, it standardizes application development and deployment environments. Team members work in identical Docker containers, avoiding the “it works on my machine” problem. Second, Docker integrates with CI/CD pipelines to automate image builds, testing, and deployment, shortening iteration cycles. Docker also supports microservice architectures and container orchestration, giving teams more flexibility in scaling applications and managing infrastructure.

## Why CI/CD Pipelines Matter

Continuous integration and continuous deployment (CI/CD) are central to modern DevOps. By automating code checks, tests, builds, and deployments, teams can release new versions more frequently while maintaining system stability and reliability. Docker plays several important roles in CI/CD.

- **Standardized build environments** - Docker keeps development, test, and production environments identical, eliminating problems caused by differences among them.
- **Faster pipelines** - Containers are lightweight and start quickly, substantially reducing CI/CD execution time.
- **Flexible testing** - Teams can easily create short-lived test containers and run multiple tests in parallel.
- **Automated image publishing** - CI/CD tools can automatically build, scan, tag, and push Docker images to a registry.
- **Blue-green deployments and canary releases** - Container isolation and reproducibility make advanced release strategies possible.

This chapter introduces popular CI/CD tools such as GitHub Actions and Drone and shows how to build a complete automated pipeline for a real project. It also shows how to integrate Docker into a local development environment and use container development extensions in an IDE to shorten local iteration cycles.

## Learning Objectives

By the end of this chapter, you will be able to:

- Explain how DevOps culture, CI/CD processes, and containerization fit together.
- Use Docker throughout the workflow, from committing code to deploying to production.
- Automate CI/CD with GitHub Actions and write and optimize workflows.
- Describe the architecture of third-party CI/CD tools such as Drone and explain how to deploy and configure them.
- Integrate Docker into a local IDE (VS Code) and use container development tools to work more efficiently.
- Apply best practices and troubleshooting techniques to common DevOps scenarios.

## Chapter Guide

* [The Complete DevOps Workflow](21.1_devops_workflow.md) — The full process from code to deployment
* [GitHub Actions](21.2_github_actions.md) — Implementing CI/CD with GitHub Actions
* [Drone](21.3_drone.md) — Introduction to the Drone CI/CD platform and its configuration
* [Drone Demo](21.4_drone_demo.md) — A hands-on demonstration of Drone in use
* [Using Docker in an IDE](21.5_ide.md) — Benefits of integrating Docker with an IDE
* [VS Code](21.6_vsCode.md) — A guide to container development in Visual Studio Code
* [Practical Examples](21.7_practical_examples.md) — DevOps use cases from real projects
* [Chapter Summary](summary.md)
