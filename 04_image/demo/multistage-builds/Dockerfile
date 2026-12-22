FROM golang:1.27-alpine AS builder

WORKDIR /go/src/github.com/go/helloworld/

COPY app.go .

RUN go mod init helloworld \
  && CGO_ENABLED=0 GOOS=linux go build -o app .

FROM alpine:3.24 AS prod

WORKDIR /root/

COPY --from=builder /go/src/github.com/go/helloworld/app .

CMD ["./app"]
