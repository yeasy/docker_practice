## Node.js

### 基本信息

[Node.js](https://en.wikipedia.org/wiki/Node.js) 是 JavaScript 运行时，常用于开发服务端和网络应用。

该仓库位于 [Docker Hub 的 Node.js 官方镜像页](https://hub.docker.com/_/node/)。具体可用版本以 Docker Hub 上的 tags 列表为准。

### 使用方法

在项目中创建一个 Dockerfile。下例假定项目包含 `package-lock.json`，入口文件为 `server.js`，监听 `8888` 端口，请按实际情况修改。

```docker
FROM node:24-alpine

WORKDIR /usr/src/app

COPY package.json package-lock.json ./
RUN npm ci --omit=dev

COPY . .

USER node
EXPOSE 8888
CMD ["node", "server.js"]
```
在 `.dockerignore` 中排除 `node_modules`，然后构建镜像并启动容器。

```bash
$ docker build -t my-nodejs-app:1.0 .
$ docker run -it --rm --name my-running-app -p 8888:8888 my-nodejs-app:1.0
```
也可以不构建镜像，直接运行当前目录中的脚本。

```bash
$ docker run -it --rm \
    --name my-running-script \
    --mount type=bind,src="$(pwd)",target=/usr/src/myapp \
    -w /usr/src/myapp \
    node:24-alpine \
    node your-daemon-or-script.js
```

### Dockerfile

请到 [Node.js 官方镜像文档目录](https://github.com/docker-library/docs/tree/master/node) 查看。
