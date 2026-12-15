## Node.js

### Overview

[Node.js](https://en.wikipedia.org/wiki/Node.js) is a JavaScript platform for developing scalable server-side and network applications.

The repository is at `https://hub.docker.com/_/node/`. See the tags list on Docker Hub for available versions.

### Usage

Create a Dockerfile in your project.

```docker
FROM node:22

## replace this with your application's default port

EXPOSE 8888
```
Then build the image and start a container.

```bash
$ docker build -t my-nodejs-app .
$ docker run -it --rm --name my-running-app my-nodejs-app
```
You can also run a simple container directly.

```bash
$ docker run -it --rm \
    --name my-running-script \
    --mount type=bind,src="$(pwd)",target=/usr/src/myapp \
    -w /usr/src/myapp \
    node:22-alpine \
    node your-daemon-or-script.js
```

### Dockerfile

See the [official Node image documentation directory](https://github.com/docker-library/docs/tree/master/node).
