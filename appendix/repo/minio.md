## MinIO

[MinIO](https://github.com/minio/minio) 是兼容 Amazon S3 接口的对象存储服务，适合存放图片、视频、日志、备份等非结构化数据。社区版采用 AGPLv3 许可证。

> ⚠️ **社区版已停止维护**：MinIO 从 2025 年 10 月起只以源代码形式分发社区版，不再提供预编译程序和新镜像；代码仓库也已归档，[项目说明](https://github.com/minio/minio#readme)写明不再维护。Docker Hub 上的 `minio/minio` 仓库已无法访问，旧教程中的 `docker run minio/minio` 会拉取失败。

### 如何选择

* **已有 MinIO 部署**：内网保存的旧镜像仍能运行，但不会再收到安全更新，应限制访问范围并安排迁移。
* **继续使用 MinIO 公司的产品**：官方现在提供采用商业许可证的 AIStor，其中 [AIStor Free](https://www.min.io/pricing) 可免费单节点部署，启动时需要许可证文件，步骤见 [AIStor 容器安装文档](https://docs.min.io/aistor/installation/container/install/)。
* **需要开源软件**：可评估 [RustFS](https://github.com/rustfs/rustfs)（Apache 2.0）、[SeaweedFS](https://github.com/seaweedfs/seaweedfs)（Apache 2.0）或 [Garage](https://garagehq.deuxfleurs.fr/)（AGPLv3）。它们对 S3 接口的支持范围不同，迁移前应使用自己的客户端和数据测试。

### 使用 RustFS 搭建 S3 兼容存储

下面的命令在本机启动单节点 RustFS，适合开发和测试。请先替换访问密钥和私有密钥；如果不设置，RustFS 会使用公开的默认值 `rustfsadmin`。

```bash
$ docker run -d --name rustfs \
    -p 127.0.0.1:9000:9000 -p 127.0.0.1:9001:9001 \
    -e RUSTFS_ACCESS_KEY=改成自己的访问密钥 \
    -e RUSTFS_SECRET_KEY=改成自己的私有密钥 \
    -v rustfs-data:/data \
    rustfs/rustfs:1.1.0
```
S3 接口地址为 `http://localhost:9000`，Web 控制台地址为 `http://localhost:9001`，使用上面设置的密钥登录。

容器以 UID 10001 运行。如果把命名卷换成宿主机目录，需要先执行 `sudo chown -R 10001:10001 <目录>`，否则服务无法写入数据。

### 离线部署

目标服务器不能访问公网时，先在联网的服务器上拉取并导出镜像：

```bash
$ docker pull rustfs/rustfs:1.1.0
$ docker save -o rustfs-1.1.0.tar rustfs/rustfs:1.1.0
```
两台服务器的 CPU 架构应当一致。导出时使用镜像名和标签，不要使用镜像 ID，否则导入后镜像没有名称。

把文件复制到目标服务器后导入，再执行上一节的启动命令：

```bash
$ docker load -i rustfs-1.1.0.tar
```
