## PHP

### 基本信息

[PHP](https://en.wikipedia.org/wiki/PHP)（PHP: Hypertext Preprocessor，超文本预处理器）是一种应用广泛的开源通用脚本语言，可嵌入到 HTML 中，尤其适合 Web 开发。

该仓库位于 [Docker Hub 的 PHP 官方镜像页](https://hub.docker.com/_/php/)。具体可用版本以 Docker Hub 上的 tags 列表为准。

### 使用方法

下面的命令运行当前目录中的一个 PHP 脚本。

```bash
$ docker run -it --rm -v "$PWD":/app -w /app php:8.5-alpine php your-script.php
```

运行 Web 应用时，可以选用内置 Apache 的 `php:8.5-apache`，或者将 `php:8.5-fpm-alpine` 与 Nginx 搭配使用。

### Dockerfile

请到 [PHP 官方镜像文档目录](https://github.com/docker-library/docs/tree/master/php) 查看。
