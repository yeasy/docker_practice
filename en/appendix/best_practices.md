## Appendix 4: Dockerfile Best Practices

This appendix presents the author's interpretation and translation of [Building best practices](https://docs.docker.com/build/building/best-practices/) from the official Docker documentation.

### General Guidelines and Recommendations

#### Keep Containers Ephemeral

Containers launched from images built with a `Dockerfile` should be as short-lived as possible. “Ephemeral” means you can stop and destroy a container, then create and configure a replacement with minimal effort.

#### Use a `.dockerignore` File

When building an image with a `Dockerfile`, start by placing the `Dockerfile` in a new, empty directory. Then add the files needed to build the image. To make builds more efficient, create a `.dockerignore` file in that directory to specify which files and directories to exclude. The exclusion patterns in `.dockerignore` use syntax similar to that of Git's `.gitignore` file.

#### Use Multi-Stage Builds

Modern versions of Docker support [multi-stage builds](../07_dockerfile/7.17_multistage_builds.md) to reduce image size. First introduced in Docker 17.05, multi-stage builds are now standard practice for production images. New projects should also evaluate BuildKit cache mounts, secret mounts, and multi-platform builds alongside multi-stage builds.

#### Avoid Installing Unnecessary Packages

Avoid installing unnecessary packages to reduce complexity, dependencies, file size, and build time. For example, leave text editors out of database images.

#### Run One Process per Container

Each container should run only one process. Separating applications into individual containers makes it easier to scale them horizontally and reuse them. For example, a web application should use three containers, one each for the web application, database, and cache.

If containers depend on one another, you can connect them through a [custom Docker network](../09_network/9.3_custom_network.md).

#### Minimize the Number of Image Layers

Balance `Dockerfile` readability and long-term maintainability against the need to minimize the number of layers.

#### Sort Multiline Arguments

Sort multiline arguments alphabetically, for example when installing multiple packages. This helps prevent duplicate entries and makes package lists easier to update. It also makes pull requests (`PRs`) easier to read and review. For readability, add a space before each backslash `\`.

Here's an example from the `buildpack-deps` image:

```docker
RUN apt-get update && apt-get install -y \
  bzr \
  cvs \
  git \
  mercurial \
  subversion
```

#### Build Cache

When building an image, Docker reads the instructions in the `Dockerfile` and executes them in order. Before executing each instruction, Docker checks the cache for an image it can reuse. If it finds one, it uses that image instead of creating it again. To disable caching during a build, pass `--no-cache=true` to `docker build`.

To use the build cache effectively, you need to understand when Docker finds a matching image and when it doesn't. The following basic rules apply:

* Starting with the base image specified by `FROM`, Docker compares the next instruction against all child images of that base image. It checks whether the instruction used to create any of those child images exactly matches the current instruction. If none matches, Docker invalidates the cache.
* In most cases, Docker simply compares the instruction in the `Dockerfile` with the one used to create the child image. Some instructions, however, require additional checks and interpretation.
* For `ADD` and `COPY`, Docker also checks the contents of the corresponding files in the image and computes a checksum for each file. The checksum excludes the last modification and access times. During a cache lookup, Docker compares these checksums with those of the files in existing images. Any change to a file, such as a change to its contents or metadata, invalidates the cache.
* Except for `ADD` and `COPY`, Docker doesn't inspect files in the intermediate container to determine whether a cache entry matches. For example, `RUN apt-get -y update` updates some files in the container, but Docker doesn't inspect those files. In this case, Docker uses only the instruction string to look up a cache entry.

Once Docker invalidates the cache, every subsequent instruction in the `Dockerfile` creates a new image without using the cache.

### Dockerfile Instructions

The following sections recommend best practices for writing individual `Dockerfile` instructions.

#### FROM

Whenever possible, base your image on a current image from an official repository. We recommend [Alpine](https://hub.docker.com/_/alpine/) because it is a complete distribution whose maintainers carefully control its size, currently under 5 MB.

#### LABEL

You can add labels to organize images, record licensing information, support automated builds, and more. Each label line starts with `LABEL` followed by one or more key-value pairs. The following examples show several possible formats. Lines beginning with `#` are comments.

> Note: If a string contains spaces, enclose it in quotes or escape the spaces. If the string itself contains quotation marks, escape them.

```docker
## Set one or more individual labels

LABEL com.example.version="0.0.1-beta"

LABEL vendor="ACME Incorporated"

LABEL com.example.release-date="2015-02-12"

LABEL com.example.version.is-production=""
```
An image can have multiple labels. We recommend grouping them in a single `LABEL` instruction.

```docker
## Set multiple labels at once, using line-continuation characters to break long lines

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

One of the most common uses of `RUN` is to install packages with `apt-get`. There are several points to keep in mind when using `RUN apt-get` to install packages.

Avoid `RUN apt-get upgrade` and `dist-upgrade` because many essential packages in base images won't upgrade in an unprivileged container. If a package in the base image is out of date, contact the image maintainer. If you know that a specific package, such as `foo`, needs an upgrade, use `apt-get install -y foo`. This command automatically upgrades `foo`.

Always combine `RUN apt-get update` and `apt-get install` in a single `RUN` instruction. For example:

```docker
RUN apt-get update && apt-get install -y \
        package-bar \
        package-baz \
        package-foo
```
Putting `apt-get update` in a separate `RUN` instruction can cause caching problems and subsequent `apt-get install` failures. Suppose you have the following `Dockerfile`:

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
Docker sees that the `RUN apt-get update` instruction in the revised file is identical to the previous one. It reuses the cached image and skips `apt-get update`. Because `apt-get update` didn't run, the subsequent `apt-get install` may install outdated versions of `curl` and `nginx`.

Using `RUN apt-get update && apt-get install -y` ensures that your Dockerfiles install the latest package versions each time they install packages, without additional code or manual intervention. This technique is called `cache busting`. You can also achieve `cache-busting` by explicitly specifying a package version. This is known as version pinning. For example:

```docker
RUN apt-get update && apt-get install -y \
    package-bar \
    package-baz \
    package-foo=1.3.*
```
Version pinning forces the build to retrieve a specific version regardless of what's in the cache. It can also reduce failures caused by unexpected changes to required packages.

The following `RUN` template illustrates all the recommendations for `apt-get`.

```docker
RUN apt-get update && apt-get install -y \
    aufs-tools \
    automake \
    build-essential \
    curl \
    dpkg-sig \
    libcap-dev \
    libsqlite3-dev \
    git \
    redis-server \
 && rm -rf /var/lib/apt/lists/*
```
Here, `redis-server` is an example package. Make sure you install the latest version.

Clearing the apt cache in `var/lib/apt/lists` also reduces image size. Because the `RUN` instruction starts with `apt-get update`, it always refreshes the package cache before running `apt-get install`.

> Note: Official Debian and Ubuntu images automatically run apt-get clean, so you don't need to call apt-get clean explicitly.

#### CMD

The `CMD` instruction runs software included in the target image and can supply arguments. In most cases, use the form `CMD ["executable", "param1", "param2"...]`. For example, if you're building an image to deploy a service such as `Apache`, you might use `CMD ["apache2", "-DFOREGROUND"]`. We recommend this form for all service images.

> Note: The exec form is a JSON array and **requires double quotes**. Writing `CMD ['apache2', '-DFOREGROUND']` doesn't produce a syntax error, but Docker can't parse it as JSON. It falls back to the shell form and executes the entire string, causing startup to fail. See [7.4 CMD](../07_dockerfile/7.4_cmd.md).

In most cases, `CMD` should provide an interactive `shell` such as Bash, Python, or Perl. Examples include `CMD ["perl", "-de0"]` and `CMD ["php", "-a"]`. With this form, running a command such as `docker run -it python` opens a `shell` that's ready to use. Use `CMD ["param", "param"]` with `ENTRYPOINT` only rarely, unless both you and your image's users are thoroughly familiar with how `ENTRYPOINT` works.

#### EXPOSE

The `EXPOSE` instruction specifies the ports on which the container will listen. Use the conventional ports for your application. For example, an image that serves web content with `Apache` should use `EXPOSE 80`, and an image that runs `MongoDB` should use `EXPOSE 27017`.

For external access, users can pass a flag to `docker run` to map the specified container port to a host port of their choice.

#### ENV

To make newly installed programs easier to run, use `ENV` to update the container's `PATH` environment variable. For example, `ENV PATH=/usr/local/nginx/bin:$PATH` ensures that `CMD ["nginx"]` runs correctly.

You can also use `ENV` to set environment variables required by the service you're containerizing, such as `PGDATA` for Postgres.

Finally, you can use `ENV` to define commonly used version numbers, as in the following example:

```docker
ENV PG_MAJOR=9.3

ENV PG_VERSION=9.3.4

RUN curl -SL http://example.com/postgres-$PG_VERSION.tar.xz | tar -xJC /usr/src/postgres && …

ENV PATH=/usr/local/postgres-$PG_MAJOR/bin:$PATH
```
Much like constants in a program, these variables let you change the software version in the container simply by updating the `ENV` instructions.

#### ADD and COPY

Although `ADD` and `COPY` have similar functions, generally prefer `COPY` because its behavior is more transparent. `COPY` simply copies local files into the container. `ADD` has less obvious features, such as extracting local tar archives and supporting remote URLs. The best use of `ADD` is therefore to extract a local tar archive automatically into the image, as in `ADD rootfs.tar.xz`.

If several steps in your `Dockerfile` use different files from the build context, use a separate `COPY` instruction for each file instead of copying all the files at once. This ensures that each step's build cache is invalidated only when the relevant files change. For example:

```docker
COPY requirements.txt /tmp/

RUN pip install --requirement /tmp/requirements.txt

COPY . /tmp/
```
If you put `COPY . /tmp/` before `RUN`, a change to any file in the `.` directory invalidates the cache for subsequent instructions.

To keep images as small as possible, use `curl` or `wget` instead of `ADD` to fetch packages from remote URLs. That way, you can delete files you no longer need after extraction and avoid adding an extra layer to the image. For example, avoid the following approach:

```docker
ADD http://example.com/big.tar.xz /usr/src/things/

RUN tar -xJf /usr/src/things/big.tar.xz -C /usr/src/things

RUN make -C /usr/src/things all
```
Use this approach instead:

```docker
RUN mkdir -p /usr/src/things \
    && curl -SL http://example.com/big.tar.xz \
    | tar -xJC /usr/src/things \
    && make -C /usr/src/things all
```
The pipeline leaves no intermediate files to delete.

Use `COPY` for all other files and directories that don't require the automatic extraction feature of `ADD`.

#### ENTRYPOINT

The best use of `ENTRYPOINT` is to set the image's main command so you can run the image as a command in its own right. Use `CMD` to supply default options.

For example, the following image provides the `s3cmd` command-line tool:

```docker
ENTRYPOINT ["s3cmd"]

CMD ["--help"]
```
Running a container from this image without arguments displays the command's help text:

```bash
$ docker run s3cmd
```
You can also supply the appropriate arguments to run a specific command:

```bash
$ docker run s3cmd ls s3://mybucket
```
This lets you use the image name as the command name on the command line.

You can also use `ENTRYPOINT` with a helper script to provide the same command-line interface even when starting the tool takes several steps.

For example, the official `Postgres` image uses the following script as its `ENTRYPOINT`:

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
> Note: The script uses the Bash builtin exec, so the final process runs as PID 1 in the container. This allows it to receive any Unix signals sent to the container.

The following instructions copy the helper script into the container and use `ENTRYPOINT` to run it at startup:

```docker
COPY ./docker-entrypoint.sh /

ENTRYPOINT ["/docker-entrypoint.sh"]
```
The script gives users several ways to interact with `Postgres`.

You can start `Postgres` with a single command:

```bash
$ docker run postgres
```
You can also run `Postgres` with arguments:

```bash
$ docker run postgres postgres --help
```
Finally, you can start a different tool altogether, such as `Bash`:

```bash
$ docker run --rm -it postgres bash
```

#### VOLUME

Use the `VOLUME` instruction to expose database files, configuration files, or files and directories created by the container. We strongly recommend using `VOLUME` to manage the parts of an image that change during operation or that users can modify.

#### USER

If a service doesn't require elevated privileges, use the `USER` instruction to switch to a non-root user. First, create the user and group in the `Dockerfile` with an instruction such as `RUN groupadd -r postgres && useradd -r -g postgres postgres`.

> Note: Docker doesn't guarantee which UID/GID a user or group receives in an image. Rebuilding the image may result in a different UID/GID. If you depend on a specific UID/GID, set it explicitly.

Avoid `sudo`. Its unpredictable TTY and signal-forwarding behavior can cause more problems than it solves. If you need functionality similar to `sudo`, such as initializing a daemon as root and running it as a non-root user, you can use [gosu](https://github.com/tianon/gosu).

Finally, to reduce the number of layers and keep things simple, avoid switching back and forth between users with `USER`.

#### WORKDIR

For clarity and reliability, always use absolute paths in `WORKDIR`. Also, use `WORKDIR` in place of instructions such as `RUN cd ... && do-something`, which are difficult to read, troubleshoot, and maintain.

### Official Image Examples

The Dockerfiles for these official images are excellent examples to follow. See [docker-library/docs](https://github.com/docker-library/docs) for details.
