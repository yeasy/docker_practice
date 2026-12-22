## Node.js

### Overview

[Node.js](https://en.wikipedia.org/wiki/Node.js) is a JavaScript runtime commonly used for server-side and network applications.

The repository is on the [official Node.js image page on Docker Hub](https://hub.docker.com/_/node/). See the tags list on Docker Hub for available versions.

### Usage

Create a Dockerfile in your project. This example assumes that the project contains `package-lock.json`, that its entry point is `server.js`, and that it listens on port `8888`. Adjust these to match your application.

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
Exclude `node_modules` in `.dockerignore`, then build the image and start a container.

```bash
$ docker build -t my-nodejs-app:1.0 .
$ docker run -it --rm --name my-running-app -p 8888:8888 my-nodejs-app:1.0
```
You can also run a script from the current directory without building an image.

```bash
$ docker run -it --rm \
    --name my-running-script \
    --mount type=bind,src="$(pwd)",target=/usr/src/myapp \
    -w /usr/src/myapp \
    node:24-alpine \
    node your-daemon-or-script.js
```

### Dockerfile

See the [official Node.js image documentation directory](https://github.com/docker-library/docs/tree/master/node).
