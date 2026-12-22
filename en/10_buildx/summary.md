## Summary

**With BuildKit as its engine, Buildx keeps the `docker build` workflow and adds cache and secret mounts, multi-target builds, multi-platform images, and build attestations.**

| Concept | Key Points |
|------|------|
| **BuildKit** | Default build engine for Linux images since Docker 23.0 |
| **Cache mounts** | `RUN --mount=type=cache` reuses downloaded dependencies and should affect only performance |
| **Secret mounts** | `RUN --mount=type=secret` passes secrets without writing them to an image layer |
| **buildx build** | `docker build` is an alias for it. The driver determines whether results are loaded locally |
| **Build checks** | `--check` checks the Dockerfile and build arguments without running the build |
| **bake** | Reads targets from HCL, JSON, or Compose files and builds multiple images at once |
| **Build attestations** | Provenance is added by default, and `--sbom=true` generates an SBOM. The classic image store does not support them |
| **Multi-architecture builds** | `--platform` specifies multiple target architectures |
| **Manifest list** | An index for a multi-architecture image. Each entry points to the image for one architecture |

### Further Reading

- [Dockerfile Instructions in Detail](../07_dockerfile/README.md): The basics of writing a Dockerfile
- [Multi-Stage Builds](../07_dockerfile/7.17_multistage_builds.md): Reducing image size
- [Dockerfile Best Practices](../appendix/best_practices.md): Writing efficient Dockerfiles
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
