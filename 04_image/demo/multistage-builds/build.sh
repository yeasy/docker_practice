#!/bin/sh
set -eu

docker build -t go/helloworld:build -f Dockerfile.build .
context=$(mktemp -d)
container=
cleanup() {
    if [ -n "$container" ]; then
        docker rm "$container" >/dev/null || echo "Check container $container" >&2
    fi
    rm -f "$context/app"
    rmdir "$context"
}
trap cleanup EXIT

container=$(docker create go/helloworld:build)
docker cp "$container:/go/src/github.com/go/helloworld/app" "$context/app"
docker build --no-cache -t go/helloworld:2 -f Dockerfile.copy "$context"
