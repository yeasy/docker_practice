# Chapter 6. Working with Registries

A **repository** groups related images, much as a project directory groups related files.

A **registry** hosts and manages repositories. In `docker.io/ubuntu`, `docker.io` identifies the registry and `ubuntu` identifies the repository. A registry can host many repositories, each containing multiple images.

In informal usage, the two terms sometimes overlap.

## Version Notes

- **Docker Registry / CNCF Distribution**: The examples in this chapter use paths compatible with `registry:2`. For new production deployments, evaluate Distribution 3.x and check configuration paths, migration instructions, and compatibility with the surrounding ecosystem. Avoid `registry:1`, which is no longer maintained.
- **Nexus 3**: Pin a specific version such as `sonatype/nexus3:3.69` instead of using `latest` to avoid compatibility problems caused by automatic upgrades.
- **Image tagging conventions**:
  - When pushing images to a production repository, specify an explicit version number, such as `myapp:v1.0.0`.
  - A tag such as `latest` can refer to different releases over time.

## When to Use a Private Registry

**Teams working with proprietary code**

- Store internal images in private repositories.
- Restrict access and audit activity.
- Consider Harbor or a managed registry from a cloud provider.

**Open-source projects and personal use**

- A public Docker Hub repository is usually sufficient and avoids the cost of operating a registry.
**Enterprise deployments**

- Plan for high availability, backups, and disaster recovery.
- Consider Nexus 3 or Harbor if a basic registry lacks the necessary features.

The deployment options below increase in complexity.

- Docker Registry provides a minimal setup for simple workloads.
- A private registry with authentication and HTTPS addresses additional production requirements.
- Nexus 3 supports enterprise features such as access control and backups.

## In This Chapter

* [Docker Hub](6.1_dockerhub.md)
* [Private Registries](6.2_registry.md)
* [Advanced Configuration for Private Registries](6.3_registry_auth.md)
* [Nexus 3](6.4_nexus3_registry.md)
