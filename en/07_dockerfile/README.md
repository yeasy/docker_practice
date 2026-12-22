# Chapter 7. Dockerfile Instructions

## What Is a Dockerfile?

A Dockerfile is a text file containing **instructions** for building an image. Instructions such as `RUN`, `COPY`, and `ADD` typically create layers by modifying the file system. Instructions such as `ENV` and `CMD` update metadata without adding file system layers.

[Chapter 4](../04_image/README.md) used `docker commit` to illustrate image layers. A manual commit can preserve temporary changes, but it leaves no reproducible build process for a production image.

Building images with a Dockerfile offers several advantages:

*   **Automation**: You can automate image builds with the `docker build` command.
*   **Repeatability**: A Dockerfile records the build steps in plain text, so anyone can repeat the same process. To get the same contents every time, you also need to pin the versions of the base image and packages.
*   **Version control**: You can track changes to a Dockerfile in a version control system such as Git.
*   **Transparency**: Anyone can read the Dockerfile to see how the image is built.

## Designing Image Layers

A Dockerfile specifies the order in which commands run and also determines which changes belong in each layer. Keep three points in mind:

- **Group related commands.** Keep `apt-get update` and `apt-get install` in the same `RUN` instruction so that installation never uses a stale package index from the build cache.
- **Choose the instruction that matches the task.** Compare `COPY` with `ADD` for adding files and `CMD` with `ENTRYPOINT` for starting the application.
- **Limit image size.** Clear caches and remove temporary files in the layer that created them. Deleting them in a later layer does not make the image smaller.

## Basic Dockerfile Structure

A typical Dockerfile identifies the base image, provides metadata, describes file system changes, and specifies how to start the container. [Section 4.5](../04_image/4.5_build.md) covers `FROM`, which sets the base image.

Comments start with `#` and must be on their own line. A `#` after an instruction is treated as an argument, so `COPY . . # copy source` breaks the build. The shell forms of `RUN`, `CMD`, and `ENTRYPOINT` are exceptions because the shell treats a trailing `#` as a comment.

The repository contains a [complete sample Dockerfile](https://github.com/yeasy/docker_practice/blob/master/examples/validated/dockerfile/Dockerfile) that you can validate with `docker buildx build --check`, along with its companion `index.html` file. The example uses `scratch`, so the structural check does not need to resolve remote base image metadata. Tests ensure that the code block below matches the file.

<!-- canonical-example: dockerfile -->
```dockerfile
FROM scratch

COPY index.html /index.html
```

### Instructions in Detail

*   [RUN — Execute Commands](7.1_run.md)
*   [COPY — Copy Files](7.2_copy.md)
*   [ADD — Copy Files from Local and Remote Sources](7.3_add.md)
*   [CMD — Set the Default Command](7.4_cmd.md)
*   [ENTRYPOINT — Set the Container Entry Point](7.5_entrypoint.md)
*   [ENV — Set Environment Variables](7.6_env.md)
*   [ARG — Define Build Arguments](7.7_arg.md)
*   [VOLUME — Declare Anonymous Volumes](7.8_volume.md)
*   [EXPOSE — Document Listening Ports](7.9_expose.md)
*   [WORKDIR — Set the Working Directory](7.10_workdir.md)
*   [USER — Set the User](7.11_user.md)
*   [HEALTHCHECK — Check Container Health](7.12_healthcheck.md)
*   [ONBUILD — Trigger Instructions in Downstream Builds](7.13_onbuild.md)
*   [LABEL — Add Image Metadata](7.14_label.md)
*   [SHELL — Choose the Default Shell](7.15_shell.md)

### Advanced Features

*   [Multi-Stage Builds](7.17_multistage_builds.md)
*   [Building a Laravel Image in Stages](7.18_multistage_builds_laravel.md)

### References and Best Practices

*   [References](7.16_references.md)

## Building Images with a Dockerfile

The basic syntax for building an image is:

```bash
docker build [options] <context-path/URL/->
```
For example, run the following command in the directory containing the Dockerfile:

```bash
docker build -t my-image:1.0 .
```

### Base Image Tags

- **Examples in this chapter** use major or minor version tags such as `ubuntu:24.04`, `node:24-alpine`, and `nginx:1.30-alpine`. Rebuilding with `docker build --pull` picks up the latest patch in that release line.
- **Do not use `latest` or omit the tag**, which means the same thing. `latest` can move to a new major version, breaking the build or changing its behavior without warning.
- **In production**, pin an exact version together with its digest, such as `nginx:1.30.9@sha256:<digest>`, so that every build uses the same base image. A pinned image does not receive security updates automatically. Update the version and rebuild regularly, with the help of a tool such as Dependabot or Renovate.

[Chapter 5](../05_container/README.md) covers tags for deploying service images.
