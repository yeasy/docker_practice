## Minio

**MinIO** is an open-source object storage service licensed under the Apache License v2.0. It is compatible with the Amazon S3 cloud storage API and is well suited to storing large volumes of unstructured data, such as images, videos, log files, backups, and container or virtual machine images. Individual objects can range in size from a few KB to 5 TB.

MinIO is a lightweight service that integrates easily with other applications, much like Node.js, Redis, or MySQL.

[Official documentation](https://docs.min.io/)

### Basic Usage

In test and development environments where you do not need to retain data, you can start the service quickly with the following command.

```bash
$ docker run -d -p 9000:9000 -p 9090:9090 minio/minio server /data --console-address ':9090'
```

### Offline Deployment

Many production environments lack internet access. In these environments, export the image from a server with internet access, then import it on the internal server where you plan to run it.

#### Export the Image

Download the `minio/minio` image on a server with internet access, then export it.

```bash
$ docker save -o minio.tar minio/minio:latest
```
> You can also use an image ID with `docker save`, but the exported image will lose its original name. Use the image name and tag to preserve the name.

#### Import the Image

Copy the archive to the internal server, then run the following command to import the image.

```bash
$ docker load -i minio.tar
```

#### Run MinIO

- Replace `/mnt/data` with the path to your data directory.
- Replace the value of `MINIO_ROOT_USER`.
- Replace the value of `MINIO_ROOT_PASSWORD`.
- Optionally, replace `minio1` with a different container name.
- If port 9000 or 9090 is already in use, change the host port on the left side of the mapping, as in `9009:9000`.

```bash
$ sudo docker run -d -p 9000:9000 -p 9090:9090 --name minio1 \
  -e "MINIO_ROOT_USER=your-username" \
  -e "MINIO_ROOT_PASSWORD=your-password" \
  -v /mnt/data:/data \
  --restart=always \
  minio/minio server /data --console-address ':9090'
```

#### Access the Web Console

Open `http://<server-ip>:9090` to access the web console.
