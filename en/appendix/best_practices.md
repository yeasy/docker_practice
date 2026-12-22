## Appendix IV. Dockerfile Best Practices

This appendix is based on [Building best practices](https://docs.docker.com/build/building/best-practices/) in the official Docker documentation, with additional notes from this book.

### General Guidelines and Recommendations

#### Keep Containers Ephemeral

You should be able to stop and destroy a container at any time and replace it with a new one that needs minimal setup and configuration. Store any data you need to keep in a volume or an external service, not in the container's writable layer.

#### Use a `.dockerignore` File

Create a `.dockerignore` file in the root of the build context to exclude files that the build does not need, such as `.git`, `node_modules`, and local keys. This speeds up builds and keeps sensitive files from being copied into the image. The syntax is similar to that of Git's `.gitignore` file.

#### Use Multi-Stage Builds

[Multi-stage builds](../07_dockerfile/7.17_multistage_builds.md) separate the build environment from the runtime environment, so the final image contains only the files needed to run the application. Stages that do not depend on each other can also run in parallel. To cache dependencies or use credentials during a build, add BuildKit [cache mounts and secret mounts](../10_buildx/10.1_buildkit.md).

#### Avoid Installing Unnecessary Packages

Unnecessary packages add dependencies, increase image size and build time, and enlarge the attack surface. For example, a database image does not need a text editor.

#### Run One Service per Container

Putting each service in its own container makes it easier to scale, upgrade, and reuse them separately. For example, you can split a web application into three containers, one each for the web service, database, and cache, and connect them through a [custom Docker network](../09_network/9.3_custom_network.md).

Limiting each container to one process is a good rule of thumb, but it is not a strict requirement. Some programs, such as Apache, create multiple worker processes themselves.

#### Keep the Number of Image Layers Reasonable

Most filesystem layers come from `RUN`, `COPY`, and `ADD` instructions. Combine related commands in a single `RUN` instruction and remove temporary files there, because a later layer cannot reduce the size of an earlier one. With multi-stage builds, you do not need to sacrifice the readability of build stages to reduce the number of layers.

#### Sort Multiline Arguments

When you install multiple packages, put each one on its own line in alphabetical order. This prevents duplicates and makes the list easier to update and review. For readability, add a space before each backslash `\`.

The `buildpack-deps` image provides an example:

```docker
RUN apt-get update && apt-get install -y --no-install-recommends \
  bzr \
  cvs \
  git \
  mercurial \
  subversion \
  && rm -rf /var/lib/apt/lists/*
```

#### Build Cache

When building an image, Docker checks in order whether each instruction in the `Dockerfile` can use an existing cache entry. The rules are as follows:

* An instruction can use the cache only if it exactly matches the instruction of the cached layer and all the layers it depends on were also found in the cache.
* For `ADD`, `COPY`, and `RUN --mount=type=bind` instructions, Docker also computes a checksum from the contents and metadata of the files involved. If the checksum changes, the cache is invalidated. The checksum does not include the modification time (`mtime`).
* For other `RUN` instructions, Docker compares only the instruction string and does not check what the command would produce. For example, `RUN apt-get -y update` still uses the cache even if the package repositories have changed.

Once the cache is invalidated for an instruction, Docker runs that instruction and every instruction after it again. Put instructions that rarely change first and those that change often last.

`docker build --no-cache` ignores the cache and runs every instruction again, but it does not update a base image that already exists locally. Add `--pull` to check for a newer base image as well. Rebuild images regularly with both options to pick up security updates.

### Dockerfile Instructions

The following sections recommend best practices for writing individual `Dockerfile` instructions.

#### FROM

Whenever possible, use [Docker Official Images](https://hub.docker.com/search?badges=official) or images from verified publishers, and choose the smallest one that meets your needs. The compressed [Alpine](https://hub.docker.com/_/alpine/) image is only a few megabytes, but it uses musl libc, so programs that depend on glibc may not run. In that case, choose the `slim` variant of the image you need.

The content behind a tag changes as the publisher updates it. For production images, pin the specific version and digest of the base image, as in `FROM alpine:3.24.2@sha256:<digest>`, and change them when updates are released.

#### LABEL

You can add labels to organize images, record licensing information, support automated builds, and more. A `LABEL` instruction takes one or more key-value pairs. The following examples show common formats.

> Note: If a value contains spaces, enclose it in quotes or escape the spaces. If the value itself contains quotation marks, escape them.

```docker
# Set one label per instruction

LABEL com.example.version="0.0.1-beta"

LABEL vendor="ACME Incorporated"

LABEL com.example.release-date="2015-02-12"

LABEL com.example.version.is-production=""
```
You can also set multiple labels in a single `LABEL` instruction. Before Docker 1.10, each `LABEL` instruction added a layer, so this format was needed to reduce the number of layers. Both formats now have the same effect, so choose the one that is easier to read.

```docker
# Use line continuations to set multiple labels in one instruction

LABEL vendor=ACME\ Incorporated \
      com.example.is-beta= \
      com.example.is-production="" \
      com.example.version="0.0.1-beta" \
      com.example.release-date="2015-02-12"
```
For valid label keys and values, see [Label keys and values](https://docs.docker.com/engine/manage-resources/labels/#label-keys-and-values). For information on querying labels, see [Manage labels on objects](https://docs.docker.com/engine/manage-resources/labels/#manage-labels-on-objects).

#### RUN

To keep your `Dockerfile` easy to read, understand, and maintain, use backslashes `\` to split long or complex `RUN` instructions across multiple lines.

##### apt-get

In images based on Debian or Ubuntu, `RUN` is often used to install packages with `apt-get`. Keep the following points in mind.

To update packages in the base image, use `docker build --pull` to get a new base image instead of running `RUN apt-get upgrade`. The latter keeps both the old and new files in the image, and it does not run again when the cache is used. If you need to upgrade only specific packages, name them in `apt-get install -y`.

Always combine `RUN apt-get update` and `apt-get install` in a single `RUN` instruction. For example:

```docker
RUN apt-get update && apt-get install -y --no-install-recommends \
    package-bar \
    package-baz \
    package-foo
```
Putting `apt-get update` in a separate `RUN` instruction causes caching problems. Suppose you have the following `Dockerfile`:

```docker
FROM ubuntu:24.04

RUN apt-get update

RUN apt-get install -y curl
```
After the build, Docker caches all the layers. Suppose you later modify `apt-get install` to add another package:

```docker
FROM ubuntu:24.04

RUN apt-get update

RUN apt-get install -y curl nginx
```
The `RUN apt-get update` instruction has not changed, so Docker uses the cache and does not run it again. The subsequent `apt-get install` relies on the old package index. It may install outdated versions, or fail because the old versions are no longer in the repository.

When the two commands are in one instruction, any change to the package list updates the index and reinstalls the packages. This technique is called cache busting. Changing a pinned version has the same effect. For example:

```docker
RUN apt-get update && apt-get install -y --no-install-recommends \
    package-bar \
    package-baz \
    package-foo=1.3.*
```
Version pinning also avoids problems caused by unexpected package upgrades.

The following `RUN` instruction, based on `ubuntu:24.04`, combines these recommendations:

```docker
RUN apt-get update && apt-get install -y --no-install-recommends \
    automake \
    build-essential \
    ca-certificates \
    curl \
    git \
    libcap-dev \
    libsqlite3-dev \
    s3cmd=2.4.* \
    && rm -rf /var/lib/apt/lists/*
```
The `--no-install-recommends` option installs only required dependencies. Deleting the package index in `/var/lib/apt/lists` reduces the image size. The next `apt-get update` downloads it again.

> **Note**: Official Debian and Ubuntu images run `apt-get clean` automatically, so you do not need to run it yourself.

##### Using Pipes

By default, `RUN` executes commands with `/bin/sh -c`, which uses only the exit code of the last command in a pipe to determine success. In the following example, the build continues even if the download fails:

```docker
RUN curl -fsSL https://example.com/data | wc -l > /number
```
To stop the build when any command in the pipe fails, enable `pipefail`. On Debian and Ubuntu, `/bin/sh` is dash, and some versions do not support this option. You can use Bash instead:

```docker
RUN ["/bin/bash", "-c", "set -o pipefail && curl -fsSL https://example.com/data | wc -l > /number"]
```

#### CMD

The `CMD` instruction specifies the default program and arguments to run when a container starts. In most cases, use the form `CMD ["executable", "param1", "param2"]`. For example, an Apache service image might specify `CMD ["apache2", "-DFOREGROUND"]`.

> **Note**: The exec form is a JSON array and **requires double quotes**. Docker interprets `CMD ['apache2', '-DFOREGROUND']` as shell form because the single quotes make it invalid JSON. The build may succeed, but the shell tries to execute the entire string at startup and fails. See [7.4 CMD](../07_dockerfile/7.4_cmd.md).

For images that do not run a service, `CMD` can start an interactive environment, as in `CMD ["python"]`, `CMD ["perl", "-de0"]`, or `CMD ["php", "-a"]`. Running `docker run -it python:3.14-slim` then opens the Python interpreter directly. The form `CMD ["param", "param"]` only supplies default arguments to `ENTRYPOINT`. Use it only if the users of your image understand how `ENTRYPOINT` works.

#### EXPOSE

The `EXPOSE` instruction declares the ports on which the container listens. Use the conventional ports for your application. For example, an image that serves web content with Apache should use `EXPOSE 80`, and an image that runs MongoDB should use `EXPOSE 27017`.

`EXPOSE` does not publish ports. For external access, users must specify a port mapping with the `-p` option of `docker run`.

#### ENV

You can use `ENV` to add installed programs to the `PATH` environment variable. For example, `ENV PATH=/usr/local/nginx/bin:$PATH` lets `CMD ["nginx"]` find the program. You can also use it to set variables that a service requires, such as `PGDATA` for PostgreSQL.

Define version numbers in one place so that an update changes only one line. Use `ARG` for versions needed only during the build, and `ENV` only for those the running container must read:

```docker
ARG PG_VERSION=18.7
ARG PG_SHA256=<checksum from the release page>

RUN set -eux; \
    curl -fSLo /tmp/postgres.tar.xz "https://example.com/postgres-${PG_VERSION}.tar.xz"; \
    echo "${PG_SHA256}  /tmp/postgres.tar.xz" | sha256sum -c -; \
    mkdir -p /usr/local/postgres; \
    tar -xJf /tmp/postgres.tar.xz -C /usr/local/postgres --strip-components=1; \
    rm /tmp/postgres.tar.xz

ENV PATH=/usr/local/postgres/bin:$PATH
```

Values set with `ENV` stay in the image. Even if a later `RUN` instruction runs `unset`, containers started from the image can still read them. Do not use `ENV` to pass passwords or other sensitive information. Set and use variables needed only during installation in the same `RUN` instruction.

#### ADD and COPY

Use `COPY` to copy files from the build context or another build stage. It only copies files, so its behavior is clear. `ADD` also extracts local tar archives and fetches files from URLs and Git repositories. Use it only when you need these features.

If several steps use different files from the build context, copy the files separately instead of all at once. The cache for each step is then invalidated only when the relevant files change. For example:

```docker
COPY requirements.txt /tmp/

RUN pip install --requirement /tmp/requirements.txt

COPY . /tmp/
```
If you put `COPY . /tmp/` before `RUN`, a change to any file in the directory causes the dependencies to be installed again.

If a file is needed only temporarily by one `RUN` instruction, use a bind mount instead. The file does not remain in the image:

```docker
RUN --mount=type=bind,source=requirements.txt,target=/tmp/requirements.txt \
    pip install --requirement /tmp/requirements.txt
```

For public remote files, the official documentation recommends `ADD`, because it invalidates the cache when the remote file changes and can verify the content with `--checksum`. By default, `ADD` does not extract archives downloaded from a URL. With Dockerfile syntax 1.17 or later, add `--unpack=true` to extract them directly (see [Section 7.3](../07_dockerfile/7.3_add.md)). With older syntax, download and extract them in a separate build stage so that the archive does not end up in the final image:

```docker
FROM alpine:3.24 AS src
ADD --checksum=sha256:<checksum> https://example.com/big.tar.xz /tmp/big.tar.xz
RUN mkdir -p /usr/src/things \
    && tar -xJf /tmp/big.tar.xz -C /usr/src/things

FROM alpine:3.24
COPY --from=src /usr/src/things /usr/src/things
```
If the download needs authentication, request headers, or retries, use `curl` or `wget`, and download, extract, and clean up in a single `RUN` instruction.

#### ENTRYPOINT

Use `ENTRYPOINT` to set the image's main command so that you can run the image as if it were that command. Use `CMD` to supply default options.

For example, the following image provides the `s3cmd` command-line tool:

```docker
ENTRYPOINT ["s3cmd"]

CMD ["--help"]
```
Without arguments, the container displays the command's help text:

```bash
$ docker run s3cmd
```
You can also supply arguments to perform a specific operation:

```bash
$ docker run s3cmd ls s3://mybucket
```
If the container needs initialization or other steps before the program starts, set `ENTRYPOINT` to a helper script. For example, this is a simplified version of the startup script in the official Postgres image:

```bash
#!/bin/bash
set -e

if [ "$1" = 'postgres' ]; then
    chown -R postgres "$PGDATA"

    if [ -z "$(ls -A "$PGDATA")" ]; then
        gosu postgres initdb
    fi

    exec gosu postgres "$@"
fi

exec "$@"
```
> Note: The script starts the final program with the `exec` builtin, so the program replaces the shell as PID 1 in the container. It can then receive the signals sent by commands such as `docker stop`.

Copy the script into the image and set it as the `ENTRYPOINT`:

```docker
COPY --chmod=755 docker-entrypoint.sh /

ENTRYPOINT ["/docker-entrypoint.sh"]
```
Users can now run the image in several ways.

Set the `POSTGRES_PASSWORD` environment variable on the host to a test password, then start Postgres:

```bash
$ docker run --rm -e POSTGRES_PASSWORD="${POSTGRES_PASSWORD:?set POSTGRES_PASSWORD}" postgres:18-alpine
```
You can also pass arguments to Postgres:

```bash
$ docker run --rm postgres:18-alpine postgres --help
```
Or you can run a different program, such as Bash:

```bash
$ docker run --rm -it postgres:18-alpine bash
```

#### VOLUME

The `VOLUME` instruction declares a directory whose contents belong in a volume. Use it for data that changes at run time, such as database files and user uploads. If the user does not mount anything at that directory when starting the container, Docker creates an anonymous volume, so explain in the image documentation how to mount a named volume. For details, see [7.8 VOLUME](../07_dockerfile/7.8_volume.md).

#### USER

If a service does not need root privileges, use the `USER` instruction to switch to a non-root user. First, create the user and group in the `Dockerfile`, for example with `RUN groupadd -r postgres && useradd --no-log-init -r -g postgres postgres`.

> **Note**: Automatically assigned UIDs and GIDs can change when you rebuild the image. Specify them explicitly if anything depends on them, such as the permissions of a volume.

Avoid installing or using `sudo` in an image. Its unpredictable TTY and signal-forwarding behavior can cause more problems than it solves. If you need functionality similar to `sudo`, such as initializing a daemon as root and running it as a non-root user, you can use [gosu](https://github.com/tianon/gosu).

Avoid switching back and forth between users with `USER`, which makes the `Dockerfile` harder to follow.

#### WORKDIR

Always use absolute paths in `WORKDIR`. To change directories, use `WORKDIR` instead of repeating instructions such as `RUN cd ... && do-something`, which are difficult to read and maintain.

### Official Image Examples

The Dockerfiles of official images are useful references when you write your own. In [docker-library/docs](https://github.com/docker-library/docs), the `README.md` for each image links to the Dockerfile for every tag.
