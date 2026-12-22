## Summary

**For every Dockerfile instruction, consider two things: which layer it changes, and whether it takes effect at build time or at runtime.** The first determines image size and whether the cache can be reused. The second determines how variables, ports, and startup commands behave. The table below lists the key points. [Section 4.5](../04_image/4.5_build.md) covers `FROM`.

| Instruction | Purpose | Key Points |
|------|------|---------|
| **FROM** | Specifies the base image | Must be the first build instruction. Only global `ARG` instructions may precede it. |
| **RUN** | Runs commands in a new layer | Put related commands in one instruction and clear caches in the same layer. Enable `pipefail` for pipelines. |
| **COPY** | Copies files | Preferred for ordinary files. `--from` copies from another stage or image. |
| **ADD** | Provides advanced file copying | Automatically extracts local tar archives. Verify URL downloads with `--checksum`. |
| **CMD** | Specifies the default command or arguments | Use the exec form. Arguments to `docker run` replace it. |
| **ENTRYPOINT** | Sets the container's entry point | Fixes the startup program. CMD supplies default arguments. Entrypoint scripts start the application with `exec`. |
| **ENV** | Sets environment variables | Takes effect at both build time and runtime. |
| **ARG** | Defines build arguments | Takes effect only at build time. Redeclare after FROM. |
| **VOLUME** | Defines an anonymous volume | Write initial files before declaring it. An empty volume receives a copy of the image’s contents. A bind mount hides them. |
| **EXPOSE** | Declares ports | Serves as documentation only. Does not automatically map ports. |
| **WORKDIR** | Sets the working directory | Replaces `RUN cd`. Creates the directory if it does not exist. |
| **USER** | Specifies the user the container runs as | A username must already exist. To switch users in a script, use `setpriv` or `gosu`. |
| **HEALTHCHECK** | Checks container health | Docker only records the status. It does not restart unhealthy containers. |
| **ONBUILD** | Defers instruction execution | Inherited only once. Triggers cannot cascade. |
| **LABEL** | Adds metadata | Use standard OCI labels in place of MAINTAINER. |
| **SHELL** | Changes the default shell | Affects only shell-form instructions. The shell must exist in the image. |

[Multi-stage builds](7.17_multistage_builds.md) separate the build environment from the runtime environment, so the final image contains only the files needed at runtime. The [Laravel example](7.18_multistage_builds_laravel.md) uses four stages to build two images, one for the application and one for NGINX.

### Quick Checklist for Production Images

Before publishing a production image, review each item on this checklist:

- [ ] The base image is pinned to an exact version and digest, with a plan for regular updates.
- [ ] The image uses a multi-stage build, and the final image contains no compiler toolchain.
- [ ] The container runs as a non-root user (`USER` instruction).
- [ ] The Dockerfile favors `COPY` over `ADD` and copies only the necessary files.
- [ ] `apt-get update`, `apt-get install`, and the index cleanup are in the same `RUN` instruction.
- [ ] Passwords and tokens do not appear in `ENV`, `ARG`, or copied files.
- [ ] The Dockerfile defines a `HEALTHCHECK`. For Kubernetes, use probes instead.
- [ ] A `.dockerignore` file excludes unnecessary files and directories such as `.git` and `node_modules`.
- [ ] The image you build is tagged with a specific version number or commit hash instead of `latest`.

> For a more comprehensive guide, see [Appendix: Dockerfile Best Practices](../appendix/best_practices.md).

### Further Reading

- [Customize Images with a Dockerfile](../04_image/4.5_build.md): An introduction to Dockerfiles
- [Multi-Stage Builds](7.17_multistage_builds.md): Reducing image size
- [Dockerfile Best Practices](../appendix/best_practices.md): A guide to writing Dockerfiles
- [Security](../18_security/README.md): Container security practices
- [Compose Template Files](../11_compose/11.5_compose_file.md): Configuration in Compose

---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
