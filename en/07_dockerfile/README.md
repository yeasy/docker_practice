# Chapter 7. Dockerfile Instructions

## What Is a Dockerfile?

A Dockerfile is a text file containing **instructions** for building an image. Instructions such as `RUN`, `COPY`, and `ADD` typically create layers by modifying the file system. Instructions such as `ENV` and `CMD` update metadata without adding file system layers.

[Chapter 4](../04_image/README.md) used `docker commit` to illustrate image layers. A manual commit can preserve temporary changes, but it leaves no reproducible build process for a production image.

Building images with a Dockerfile offers several advantages:

*   **Automation**: You can automate image builds with the `docker build` command.
*   **Reproducibility**: A Dockerfile records the build steps in plain text, helping ensure consistent results across builds.
*   **Version control**: You can track changes to a Dockerfile in a version control system such as Git.
*   **Transparency**: Anyone can read the Dockerfile to see how the image is built.

## Designing Image Layers

**A Dockerfile describes how to build an image.** Each file system change has a lasting effect on the image’s contents and size.

A Bash script specifies a sequence of commands. A Dockerfile also determines which changes belong in each layer.

- **Group related commands.** Keep `RUN apt-get update && apt-get install ...` in a single instruction so installation uses the package index from the same step.
- **Choose the instruction that matches the task.** Compare `COPY` with `ADD` for adding files and `CMD` with `ENTRYPOINT` for starting the application.
- **Limit image size.** Clear caches and remove temporary files in the same layer that created them.

## Basic Dockerfile Structure

A typical Dockerfile identifies the base image, provides maintainer metadata, describes file system changes, and specifies how to start the container.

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

The reference below covers common questions and best practices.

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

### Best Practices for Version Numbers

The base image tags in this chapter’s Dockerfile examples follow these guidelines:

- **Example tags**. The examples use familiar references such as `ubuntu:24.04`, `alpine`, and `nginx` as written.
- **Base images**. A major or minor version tag such as `node:22` or `python:3.12` lets rebuilds pick up new patches, including security fixes, when Docker pulls the updated base image.
- **Service images**. Pin the exact version at deployment time, as described in [Chapter 5](../05_container/README.md).
- **Version trade-offs**. The `latest` tag can change unexpectedly. A full version such as `20.10.0` requires an explicit update to pick up newer patches.

When using these examples, choose versions that meet the requirements of your production environment.

The examples throughout this chapter illustrate additional uses of `docker build`.
