## MinIO

[MinIO](https://github.com/minio/minio) is an object storage service compatible with the Amazon S3 API. It is suited to unstructured data such as images, videos, logs, and backups. The community edition is licensed under AGPLv3.

> ⚠️ **The community edition is no longer maintained**: Since October 2025, MinIO has distributed the community edition as source code only, without prebuilt binaries or new images. The repository has since been archived, and its [README](https://github.com/minio/minio#readme) states that it is no longer maintained. The `minio/minio` repository on Docker Hub is no longer accessible, so `docker run minio/minio` in older tutorials fails to pull the image.

### Choosing an Option

* **You already run MinIO**: Old images saved on an internal network still run, but they will not receive security updates. Restrict access to them and plan a migration.
* **You want to stay with MinIO's products**: The company now offers the commercially licensed AIStor. [AIStor Free](https://www.min.io/pricing) supports single-node deployments at no charge but needs a license file to start. See the [AIStor container installation guide](https://docs.min.io/aistor/installation/container/install/).
* **You need open-source software**: Consider [RustFS](https://github.com/rustfs/rustfs) (Apache 2.0), [SeaweedFS](https://github.com/seaweedfs/seaweedfs) (Apache 2.0), or [Garage](https://garagehq.deuxfleurs.fr/) (AGPLv3). They support different parts of the S3 API, so test them with your own clients and data before migrating.

### Running S3-Compatible Storage with RustFS

The following command starts a single-node RustFS server on the local machine for development and testing. Replace the access key and secret key first. If you leave them unset, RustFS uses the publicly known default `rustfsadmin` for both.

```bash
$ docker run -d --name rustfs \
    -p 127.0.0.1:9000:9000 -p 127.0.0.1:9001:9001 \
    -e RUSTFS_ACCESS_KEY=your-access-key \
    -e RUSTFS_SECRET_KEY=your-secret-key \
    -v rustfs-data:/data \
    rustfs/rustfs:1.1.0
```
The S3 API is available at `http://localhost:9000` and the web console at `http://localhost:9001`. Sign in with the keys you set above.

The container runs as UID 10001. If you mount a host directory instead of a named volume, first run `sudo chown -R 10001:10001 <directory>`. Otherwise, the service cannot write its data.

### Offline Deployment

If the target server has no internet access, pull and export the image on a server that does:

```bash
$ docker pull rustfs/rustfs:1.1.0
$ docker save -o rustfs-1.1.0.tar rustfs/rustfs:1.1.0
```
Both servers should have the same CPU architecture. Export the image by name and tag, not by image ID. Otherwise, the imported image has no name.

Copy the file to the target server, import it, and then run the start command from the previous section:

```bash
$ docker load -i rustfs-1.1.0.tar
```
