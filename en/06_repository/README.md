# Chapter 6. Working with Registries

A **repository** is where related images are stored.

A **registry** is the service that manages repositories. One registry can host many repositories, and each repository can hold several versions of an image, distinguished by tags. In `docker.io/library/ubuntu`, `docker.io` is the registry address and `library/ubuntu` is the repository name.

Most of the time, you do not need to distinguish strictly between the two terms.

## Version Notes

- **Distribution (Docker Registry)**: This chapter uses Distribution 3.x, published as the `registry:3` image. Its default configuration path differs from 2.x, so you need to adjust your setup when upgrading from `registry:2`.
- **Nexus 3**: This chapter uses `sonatype/nexus3:3.99.2`.
- **Image tags**: Push images with an explicit version number, such as `myapp:v1.0.0`, and do not rely on `latest`.

## When to Use a Private Registry

**Open-source projects and personal use**: Public repositories on Docker Hub are usually enough. There is no need to run your own registry.

**Development teams**: Use a private registry if your images contain code that cannot be made public, or if you need access control and auditing. A managed registry from a cloud provider requires no maintenance on your part. You can also deploy a product such as Harbor yourself.

**Enterprise deployments**: Besides access control, plan for high availability, backups, and disaster recovery. Choose a more complete product such as Harbor or Nexus 3 over a basic registry. High availability in Nexus 3 is available only in the paid Pro edition.

This chapter covers, in order:

- Docker Registry, a minimal setup for local experiments
- Advanced configuration, which adds authentication and HTTPS to the registry
- Nexus 3, which manages images and other packages together and supports access control

## In This Chapter

* [Docker Hub](6.1_dockerhub.md)
* [Private Registries](6.2_registry.md)
* [Advanced Configuration for Private Registries](6.3_registry_auth.md)
* [Nexus 3](6.4_nexus3_registry.md)
