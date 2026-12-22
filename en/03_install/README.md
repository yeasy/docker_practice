# Chapter 3. Installing Docker

This chapter explains how to install Docker on Linux, macOS, and Windows 10/11. For complete instructions for each platform, see Docker’s official [installation guides](https://docs.docker.com/get-started/get-docker/).

Docker Engine has two update channels, `stable` and `test`. The `test` channel includes prerelease versions, and the `test.docker.com` script uses it by default. Use it only in test environments.

## Choosing an Installation Method

### Production vs. Development Environments

For **production servers**, install Docker from its official APT or RPM repositories so that you can pin versions and get security updates through the package manager. Test each upgrade before rolling it out. Docker Engine is supported by the Moby project’s maintainers and community. Docker, Inc. [does not provide support for it](https://docs.docker.com/engine/install/#support).

For **development environments**, choose by operating system:

- On Linux, the official repositories are still the first choice. In a disposable test environment, you can use the `get.docker.com` script.
- On macOS and Windows, use Docker Desktop. Larger businesses and government entities need a paid subscription.

### Faster Downloads in Mainland China

Packages and images come from different servers, so configure each separately.

- **Packages**: If `download.docker.com` is slow, use a package mirror such as [Tsinghua University](https://mirrors.tuna.tsinghua.edu.cn/help/docker-ce/) or Tencent Cloud (`https://mirrors.cloud.tencent.com/docker-ce`). Replace `https://download.docker.com` in the commands in this chapter with the mirror address. For RPM repositories, also replace the address in `/etc/yum.repos.d/docker-ce.repo`. Mirrors differ in the distributions they carry and how often they synchronize, so check that the version you need is available.
- **Images**: After installing Docker, follow [3.9 Registry Mirrors](3.9_mirror.md).

## Detailed Installation Guides

* [Ubuntu](3.1_ubuntu.md)
* [Debian](3.2_debian.md)
* [Fedora](3.3_fedora.md)
* [CentOS](3.4_centos.md), including Rocky Linux and AlmaLinux
* [Raspberry Pi](3.5_raspberry-pi.md)
* [Offline Installation on Linux](3.6_offline.md)
* [macOS](3.7_mac.md)
* [Windows 10/11](3.8_windows.md)
* [Registry Mirrors](3.9_mirror.md)
* [Enabling Experimental Features](3.10_experimental.md)
