# 第八章 数据管理

容器的可写层随容器一起删除。需要持久保存、在容器间共享，或不希望写入磁盘的数据，应通过挂载放在可写层之外。Docker 常用的三类挂载如图 8-1 所示。

<p align="center">
  <img src="./_images/types-of-mounts.png" alt="Docker 数据挂载类型">
</p>

图 8-1：Docker 数据挂载类型示意图

* [数据卷](8.1_volume.md)
* [挂载主机目录](8.2_bind-mounts.md)
* [tmpfs 挂载](8.3_tmpfs.md)
