## Summary

This chapter covered all the core Dockerfile instructions in detail. The following table summarizes the key points for each instruction.

| Instruction | Purpose | Key Points |
|------|------|---------|
| **FROM** | Specifies the base image | Must be the first build instruction. Only global `ARG` instructions may precede it. |
| **RUN** | Runs commands in a new layer | Combine commands and clear caches to reduce image size. |
| **COPY** | Copies files | Preferred for copying files. Supports `--from`. |
| **ADD** | Provides advanced file copying | Automatically extracts tar archives. Use `--checksum` for public remote artifacts. |
| **CMD** | Specifies the default command at container startup | Arguments to `docker run` can override it. |
| **ENTRYPOINT** | Sets the container's entry point | Fixes the startup command. CMD supplies default arguments. |
| **ENV** | Sets environment variables | Takes effect at both build time and runtime. |
| **ARG** | Defines build arguments | Takes effect only at build time. Redeclare after FROM. |
| **VOLUME** | Defines an anonymous volume | At runtime, the mount obscures the directory in the image. How subsequent writes during the build are handled depends on the builder. |
| **EXPOSE** | Declares ports | Serves as documentation only. Does not automatically map ports. |
| **WORKDIR** | Sets the working directory | Replaces `RUN cd`. Creates the directory if it does not exist. |
| **USER** | Specifies the user the container runs as | The user must already exist. Using gosu is recommended. |
| **HEALTHCHECK** | Checks container health | Supports the starting, healthy, and unhealthy states. |
| **ONBUILD** | Defers instruction execution | Inherited only once. Triggers cannot cascade. |
| **LABEL** | Adds metadata | Use standard OCI labels in place of MAINTAINER. |
| **SHELL** | Changes the default shell | The recommended setting is `["/bin/bash", "-o", "pipefail", "-c"]`. |

### Quick Checklist for Production Images

Before deploying an image to production, review each item on this checklist:

- [ ] The base image is a minimal variant such as `alpine` or `distroless`.
- [ ] The image uses a [multi-stage build](7.17_multistage_builds.md), and the final image contains no compiler toolchain.
- [ ] The container runs as a non-root user (`USER` instruction).
- [ ] The Dockerfile favors `COPY` over `ADD` and copies only the necessary files.
- [ ] A single `RUN` instruction combines `apt-get update && install && rm -rf /var/lib/apt/lists/*`.
- [ ] The Dockerfile defines a `HEALTHCHECK`.
- [ ] A `.dockerignore` file excludes unnecessary files and directories such as `.git` and `node_modules`.
- [ ] The image tag uses a specific version number or commit hash instead of `latest`.

> For a more comprehensive guide, see [Appendix: Dockerfile Best Practices](../appendix/best_practices.md).

### Further Reading

- [Customize Images with a Dockerfile](../04_image/4.5_build.md): An introduction to Dockerfiles
- [Multi-Stage Builds](7.17_multistage_builds.md): Reducing image size
- [Dockerfile Best Practices](../appendix/best_practices.md): A guide to writing Dockerfiles
- [Security](../18_security/README.md): Container security practices
- [Compose Template Files](../11_compose/11.5_compose_file.md): Configuration in Compose
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
