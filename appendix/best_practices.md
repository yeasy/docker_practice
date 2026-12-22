## 附录四：Dockerfile 最佳实践

本附录根据 Docker 官方文档 [Building best practices](https://docs.docker.com/build/building/best-practices/) 整理，并补充了本书的说明。

### 一般性的指南和建议

#### 容器应该是短暂的

从镜像启动的容器应当可以随时停止、销毁，再用极少的设置和配置创建新容器替换。因此，需要保留的数据应存放在数据卷或外部服务中，不要留在容器的可写层里。

#### 使用 `.dockerignore` 文件

在构建上下文的根目录下创建 `.dockerignore` 文件，排除 `.git`、`node_modules`、本地密钥等与构建无关的文件，可以加快构建，也能避免把敏感文件复制到镜像中。它的语法与 Git 的 `.gitignore` 文件相似。

#### 使用多阶段构建

[多阶段构建](../07_dockerfile/7.17_multistage_builds.md)把编译环境和运行环境分开，最终镜像只包含运行应用所需的文件。互不依赖的阶段还可以并行构建。需要缓存依赖或使用凭据时，可以配合 BuildKit 的[缓存挂载和 secret 挂载](../10_buildx/10.1_buildkit.md)。

#### 避免安装不必要的包

不必要的包会增加依赖、镜像体积和构建时间，也会扩大攻击面。例如，数据库镜像中不需要文本编辑器。

#### 一个容器只负责一项服务

将不同的服务放到不同的容器中，便于单独扩展、升级和复用。例如，一个 Web 应用可以拆分为 Web 服务、数据库和缓存三个容器，并通过 [Docker 自定义网络](../09_network/9.3_custom_network.md)互相访问。

每个容器只运行一个进程是常用的经验做法，但不是硬性规定。有些程序本身就会创建多个工作进程，例如 Apache。

#### 合理控制镜像层数

文件系统层主要由 `RUN`、`COPY` 和 `ADD` 指令产生。应把相关的命令合并到同一条 `RUN` 指令中，并在其中清理临时文件，因为后面的层无法减小前面的层。使用多阶段构建时，不必为了减少层数而牺牲构建阶段的可读性。

#### 将多行参数排序

安装多个包时，将它们分行书写并按字母顺序排列，可以避免重复，也便于修改和审查。建议在反斜杠 `\` 之前添加一个空格，以增加可读性。

下面是来自 `buildpack-deps` 镜像的例子：

```docker
RUN apt-get update && apt-get install -y --no-install-recommends \
  bzr \
  cvs \
  git \
  mercurial \
  subversion \
  && rm -rf /var/lib/apt/lists/*
```

#### 构建缓存

构建镜像时，Docker 依次检查 `Dockerfile` 中的每条指令能否使用已有的缓存。匹配规则如下：

* 指令与缓存中对应层的指令完全一致，并且它依赖的前面各层都命中缓存时，才能使用缓存。
* 对于 `ADD`、`COPY` 以及使用绑定挂载的 `RUN --mount=type=bind` 指令，还会根据涉及文件的内容和元数据计算校验和，校验和变化则缓存失效。文件的修改时间（`mtime`）不计入校验和。
* 对于其他 `RUN` 指令，只比较指令字符串，不检查命令会产生什么结果。例如，即使软件源已经更新，`RUN apt-get -y update` 仍会命中缓存。

一旦某条指令的缓存失效，它之后的所有指令都会重新执行。因此，应把不常变化的指令放在前面，把经常变化的指令放在后面。

`docker build --no-cache` 会忽略缓存，重新执行全部指令，但不会更新本地已有的基础镜像；需要同时检查基础镜像的更新时，加上 `--pull` 选项。建议定期用这两个选项重新构建镜像，以获得安全更新。

### Dockerfile 指令

下面针对 `Dockerfile` 中各种指令的最佳编写方式给出建议。

#### FROM

尽可能选择 [Docker 官方镜像](https://hub.docker.com/search?badges=official)或经过认证的发行方提供的镜像，并在满足需求的前提下选择较小的镜像。[Alpine](https://hub.docker.com/_/alpine/) 镜像的压缩体积只有几 MB，但它使用 musl libc，依赖 glibc 的程序可能无法运行，这时可以选择各镜像的 `slim` 版本。

标签指向的内容会随发行方更新而变化。生产镜像应固定基础镜像的具体版本和摘要，例如 `FROM alpine:3.24.2@sha256:<摘要>`，并在有更新时及时修改。

#### LABEL

镜像标签（Label）可以用来组织镜像、记录许可信息、辅助自动化构建等。`LABEL` 指令后面是一个或多个键值对，常见写法如下。

> 注意：值中包含空格时，必须用引号括起来或对空格转义；值本身包含引号时，必须对引号转义。

```docker
# 每条指令设置一个标签

LABEL com.example.version="0.0.1-beta"

LABEL vendor="ACME Incorporated"

LABEL com.example.release-date="2015-02-12"

LABEL com.example.version.is-production=""
```
也可以在一条 `LABEL` 指令中设置多个标签。Docker 1.10 之前的版本会为每条 `LABEL` 指令增加一层，需要用这种写法减少层数；现在两种写法的效果相同，可以按可读性选择。

```docker
# 用续行符将多个标签写在一条指令中

LABEL vendor=ACME\ Incorporated \
      com.example.is-beta= \
      com.example.is-production="" \
      com.example.version="0.0.1-beta" \
      com.example.release-date="2015-02-12"
```
关于标签可以接受的键值对，参考 [Label keys and values](https://docs.docker.com/engine/manage-resources/labels/#label-keys-and-values)。关于查询标签信息，参考 [Manage labels on objects](https://docs.docker.com/engine/manage-resources/labels/#manage-labels-on-objects)。

#### RUN

较长或较复杂的 `RUN` 指令应当用反斜杠 `\` 分成多行，以便阅读和维护。

##### apt-get

在基于 Debian 或 Ubuntu 的镜像中，`RUN` 指令常用来通过 `apt-get` 安装软件包，需要注意以下几点。

需要更新基础镜像中的软件包时，优先使用 `docker build --pull` 获取新的基础镜像，而不是执行 `RUN apt-get upgrade`。后者会在镜像中同时保留新旧两份文件，使用缓存时也不会重新执行。如果只需要升级个别软件包，用 `apt-get install -y` 指定它即可。

始终将 `apt-get update` 和 `apt-get install` 写在同一条 `RUN` 指令中，例如：

```docker
RUN apt-get update && apt-get install -y --no-install-recommends \
    package-bar \
    package-baz \
    package-foo
```
如果将 `apt-get update` 放在单独的 `RUN` 指令中，缓存会带来问题。假设有以下 `Dockerfile`：

```docker
FROM ubuntu:24.04

RUN apt-get update

RUN apt-get install -y curl
```
构建后，所有的层都保存在缓存中。后来在 `apt-get install` 中添加了一个包：

```docker
FROM ubuntu:24.04

RUN apt-get update

RUN apt-get install -y curl nginx
```
`RUN apt-get update` 指令没有变化，因此 Docker 直接使用缓存，不会重新执行。后面的 `apt-get install` 只能依据旧的软件包索引，可能安装过时的版本，也可能因为软件源中已经没有旧版本而失败。

将两条命令写在一起后，只要修改了软件包列表，就会同时更新索引并重新安装，这种做法称为缓存破坏（cache busting）。修改固定的版本号也有同样的效果，例如：

```docker
RUN apt-get update && apt-get install -y --no-install-recommends \
    package-bar \
    package-baz \
    package-foo=1.3.*
```
固定版本还可以避免软件包意外升级导致的问题。

下面的 `RUN` 指令以 `ubuntu:24.04` 为基础镜像，综合了以上建议：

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
`--no-install-recommends` 只安装必需的依赖。删除 `/var/lib/apt/lists` 中的软件包索引可以减小镜像体积，下次安装时 `apt-get update` 会重新下载索引。

> 注意：官方的 Debian 和 Ubuntu 镜像会自动运行 `apt-get clean`，无须显式调用。

##### 使用管道

`RUN` 指令默认用 `/bin/sh -c` 执行命令，只根据管道中最后一个命令的退出码判断是否成功。例如，下面的指令即使下载失败，构建也会继续：

```docker
RUN curl -fsSL https://example.com/data | wc -l > /number
```
需要让管道中任一命令失败时都中止构建，应启用 `pipefail`。Debian 和 Ubuntu 的 `/bin/sh` 是 dash，部分版本不支持该选项，可以改用 Bash：

```docker
RUN ["/bin/bash", "-c", "set -o pipefail && curl -fsSL https://example.com/data | wc -l > /number"]
```

#### CMD

`CMD` 指令指定容器启动时默认运行的程序和参数，大多数情况下应使用 `CMD ["executable", "param1", "param2"]` 形式。例如，Apache 服务的镜像可以使用 `CMD ["apache2", "-DFOREGROUND"]`。

> 注意：exec 形式是 JSON 数组，**必须用双引号**。写成 `CMD ['apache2', '-DFOREGROUND']` 并不会报错，但 Docker 解析不出 JSON，会退回 shell 形式执行整串字符，导致启动失败。参见 [7.4 CMD](../07_dockerfile/7.4_cmd.md)。

对于不提供服务的镜像，`CMD` 可以启动一个交互式环境，例如 `CMD ["python"]`、`CMD ["perl", "-de0"]` 或 `CMD ["php", "-a"]`。这样，执行 `docker run -it python:3.14-slim` 就会直接进入 Python 解释器。`CMD ["param", "param"]` 形式只为 `ENTRYPOINT` 提供默认参数，仅在镜像的使用者熟悉 `ENTRYPOINT` 的工作方式时使用。

#### EXPOSE

`EXPOSE` 指令声明容器监听的端口，应当使用应用的惯用端口。例如，提供 Apache Web 服务的镜像使用 `EXPOSE 80`，提供 MongoDB 服务的镜像使用 `EXPOSE 27017`。

`EXPOSE` 不会发布端口。需要从外部访问时，用户应在执行 `docker run` 时用 `-p` 选项指定端口映射。

#### ENV

`ENV` 可以将安装的程序加入 `PATH` 环境变量。例如，设置 `ENV PATH=/usr/local/nginx/bin:$PATH` 后，`CMD ["nginx"]` 就能找到程序。它也可以设置服务所需的环境变量，比如 Postgres 的 `PGDATA`。

版本号宜集中定义，更新时只改一处。只在构建时使用的版本号用 `ARG` 定义，容器运行时也要读取的才用 `ENV`：

```docker
ARG PG_VERSION=18.7
ARG PG_SHA256=<发布页提供的校验值>

RUN set -eux; \
    curl -fSLo /tmp/postgres.tar.xz "https://example.com/postgres-${PG_VERSION}.tar.xz"; \
    echo "${PG_SHA256}  /tmp/postgres.tar.xz" | sha256sum -c -; \
    mkdir -p /usr/local/postgres; \
    tar -xJf /tmp/postgres.tar.xz -C /usr/local/postgres --strip-components=1; \
    rm /tmp/postgres.tar.xz

ENV PATH=/usr/local/postgres/bin:$PATH
```

`ENV` 设置的值会保留在镜像中，即使在后面的 `RUN` 指令中执行 `unset`，从镜像启动的容器仍能读到它。因此，不要用 `ENV` 传递密码等敏感信息；只在安装过程中使用的变量，应在同一条 `RUN` 指令中设置和使用。

#### ADD 和 COPY

从构建上下文或其他构建阶段复制文件时，使用 `COPY`，它只做复制，行为明确。`ADD` 还会自动解压本地 tar 包，并支持从 URL 和 Git 仓库获取文件，只在需要这些功能时使用。

如果多个步骤使用构建上下文中的不同文件，应分别复制，而不是一次复制全部文件。这样，每个步骤的缓存只在相关文件变化时失效。例如：

```docker
COPY requirements.txt /tmp/

RUN pip install --requirement /tmp/requirements.txt

COPY . /tmp/
```
如果将 `COPY . /tmp/` 放在 `RUN` 指令之前，目录中任何文件的变化都会导致依赖重新安装。

只在某条 `RUN` 指令中临时使用的文件，可以改用绑定挂载，文件不会留在镜像中：

```docker
RUN --mount=type=bind,source=requirements.txt,target=/tmp/requirements.txt \
    pip install --requirement /tmp/requirements.txt
```

下载公开的远程文件时，官方文档推荐使用 `ADD`，因为它能在远程文件变化时使缓存失效，还可以用 `--checksum` 校验内容。从 URL 下载的压缩包默认不解压。Dockerfile 语法 1.17 起可加 `--unpack=true` 直接解压（见 [7.3 节](../07_dockerfile/7.3_add.md)）；使用旧语法时，应在单独的构建阶段中下载和解压，避免压缩包留在最终镜像里：

```docker
FROM alpine:3.24 AS src
ADD --checksum=sha256:<校验和> https://example.com/big.tar.xz /tmp/big.tar.xz
RUN mkdir -p /usr/src/things \
    && tar -xJf /tmp/big.tar.xz -C /usr/src/things

FROM alpine:3.24
COPY --from=src /usr/src/things /usr/src/things
```
如果下载时需要认证、请求头或重试，则使用 `curl` 或 `wget`，并在同一条 `RUN` 指令中完成下载、解压和清理。

#### ENTRYPOINT

`ENTRYPOINT` 适合用来设置镜像的主命令，使镜像可以像命令一样运行，并由 `CMD` 提供默认选项。

例如，下面的镜像提供了命令行工具 `s3cmd`：

```docker
ENTRYPOINT ["s3cmd"]

CMD ["--help"]
```
不带参数运行时，显示命令帮助：

```bash
$ docker run s3cmd
```
也可以提供参数来执行某个操作：

```bash
$ docker run s3cmd ls s3://mybucket
```
如果启动前还需要执行初始化等步骤，可以将 `ENTRYPOINT` 设置为辅助脚本。例如，Postgres 官方镜像的启动脚本可以简化为：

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
> 注意：脚本用内置命令 `exec` 启动最终的程序，使它替换 shell 成为容器中 PID 为 1 的进程，从而能够接收 `docker stop` 等命令发送的信号。

将脚本复制到镜像中，并设置为 `ENTRYPOINT`：

```docker
COPY --chmod=755 docker-entrypoint.sh /

ENTRYPOINT ["/docker-entrypoint.sh"]
```
这样，用户可以用几种不同的方式运行镜像。

先在宿主机的环境变量 `POSTGRES_PASSWORD` 中设置测试密码，再启动 Postgres：

```bash
$ docker run --rm -e POSTGRES_PASSWORD="${POSTGRES_PASSWORD:?set POSTGRES_PASSWORD}" postgres:18-alpine
```
也可以向 Postgres 传递参数：

```bash
$ docker run --rm postgres:18-alpine postgres --help
```
还可以运行其他程序，比如 Bash：

```bash
$ docker run --rm -it postgres:18-alpine bash
```

#### VOLUME

`VOLUME` 指令声明需要存放在数据卷中的目录，适合数据库文件、用户上传的文件等会在运行时变化的内容。用户启动容器时没有挂载该目录，Docker 就会创建匿名卷，因此镜像文档中应说明如何挂载命名卷，详见 [7.8 VOLUME](../07_dockerfile/7.8_volume.md)。

#### USER

如果服务不需要 root 权限，应使用 `USER` 指令切换到非 root 用户。先在 `Dockerfile` 中创建用户和用户组，例如 `RUN groupadd -r postgres && useradd --no-log-init -r -g postgres postgres`。

> 注意：自动分配的 UID 和 GID 可能在重新构建镜像后改变。如果数据卷的权限等设置依赖它们，应显式指定。

避免在镜像中安装或使用 `sudo`，它的 TTY 和信号转发行为难以预料，容易引发问题。如果需要先以 root 用户完成初始化，再以非 root 用户运行服务，可以使用 [gosu](https://github.com/tianon/gosu)。

避免用 `USER` 频繁地来回切换用户，以免 `Dockerfile` 难以理解。

#### WORKDIR

`WORKDIR` 应始终使用绝对路径。需要切换目录时使用 `WORKDIR`，不要反复书写 `RUN cd ... && do-something` 这类难以阅读和维护的指令。

### 官方镜像示例

编写 Dockerfile 时可以参考官方镜像的写法。[docker-library/docs](https://github.com/docker-library/docs) 中各镜像的 `README.md` 列出了每个标签对应的 Dockerfile 链接。
