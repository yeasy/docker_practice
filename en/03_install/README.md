# Chapter 3. Installing Docker

Docker Engine offers two main update channels, `stable` and `test`. The `test.docker.com` site uses the test channel, which is suitable for evaluating prerelease versions. It is not recommended for production use.

The official Docker website provides [installation guides](https://docs.docker.com/get-started/get-docker/) for a variety of environments. This chapter focuses on installing Docker on `Linux`, `Windows 10/11`, and `macOS`.

## Choosing an Installation Method

Choose an installation method based on where Docker will run.

### Production vs. Development Environments

**Production environments** (server deployments)

- Prefer **installation from the official APT/YUM repositories** (Ubuntu, Debian, Fedora, CentOS).
- Benefits include official security updates, long-term technical support, and straightforward version management.
- The extra setup steps simplify maintenance and help keep production systems stable.

**Development environments** (local development machines, test servers)

- **Configure Docker’s official package repositories** and install Docker with your package manager.
- For a quick, automated installation in a disposable test environment, use the official script (`get.docker.com`).
- In mainland China, choose a nearby package mirror to avoid delays during installation.

### Faster Downloads in Mainland China

If access to Docker’s official repositories is slow, use a mirror for the relevant type of download.

- **During installation**, use a local package mirror such as Alibaba Cloud or Tencent Cloud.
- **After installation**, configure a [registry mirror](3.9_mirror.md) to speed up routine image pulls during development.

### Special Cases

- **Raspberry Pi/ARM platforms**. See [3.5 Raspberry Pi](3.5_raspberry-pi.md).
- **Offline environments**. See [3.6 Offline Installation on Linux](3.6_offline.md).
- **macOS/Windows**. Docker Desktop is the officially recommended all-in-one solution.
- **Experimental features**. See [3.10 Enabling Experimental Features](3.10_experimental.md).

## Detailed Installation Guides

* [Ubuntu](3.1_ubuntu.md)
* [Debian](3.2_debian.md)
* [Fedora](3.3_fedora.md)
* [CentOS](3.4_centos.md)
* [Raspberry Pi](3.5_raspberry-pi.md)
* [Offline Installation on Linux](3.6_offline.md)
* [macOS](3.7_mac.md)
* [Windows 10/11](3.8_windows.md)
* [Registry Mirrors](3.9_mirror.md)
* [Enabling Experimental Features](3.10_experimental.md)
