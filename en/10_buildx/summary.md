## Summary

Docker Buildx uses BuildKit to build images for multiple platforms and generate metadata about their contents and origins.

| Concept | Key Points |
|------|------|
| **BuildKit** | Next-generation build engine enabled by default in Docker 23 and later |
| **Cache mounts** | `RUN --mount=type=cache` speeds up dependency installation |
| **Secret mounts** | `RUN --mount=type=secret` passes secrets securely |
| **buildx build** | Replaces `docker build` and supports additional build features |
| **Build checks** | `--check` checks the Dockerfile and build arguments without running the build |
| **Multi-architecture builds** | `--platform` builds images for multiple architectures with a single command |
| **Manifest list** | An index file for a multi-architecture image |
| **SBOM** | `--sbom=true` generates a software bill of materials |

### Further Reading

- [Dockerfile Instructions in Detail](../07_dockerfile/README.md): The basics of writing a Dockerfile
- [Multi-Stage Builds](../07_dockerfile/7.17_multistage_builds.md): Reducing image size
- [Dockerfile Best Practices](../appendix/best_practices.md): Writing efficient Dockerfiles
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
