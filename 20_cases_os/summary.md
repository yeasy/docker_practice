## 本章小结

**选择基础镜像，先确认依赖能否运行，再比较体积和维护期。**

* BusyBox 把常用命令集成在一个文件中，没有包管理器，适合临时调试。
* Alpine 体积小，使用 musl libc 和 `apk`；依赖只提供 glibc 二进制时不宜迁移。
* Debian 和 Ubuntu 使用 glibc 和 `apt`，软件包丰富，安装软件前要先执行 `apt-get update`。
* CentOS Linux 已停止维护，新项目可按需选用 AlmaLinux、Rocky Linux、UBI 或 CentOS Stream。
* Fedora 的软件版本较新，每个版本只维护约 13 个月，适合开发和测试。
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
