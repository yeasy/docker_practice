## Summary

**When choosing a base image, first confirm that your dependencies run on it, then compare size and maintenance period.**

* BusyBox bundles common commands into a single file and has no package manager. It is best for quick debugging.
* Alpine is small and uses musl libc and `apk`. Do not migrate to it if a dependency ships only as glibc binaries.
* Debian and Ubuntu use glibc and `apt` and offer a wide selection of packages. Run `apt-get update` before you install anything.
* CentOS Linux is no longer maintained. For new projects, choose AlmaLinux, Rocky Linux, UBI, or CentOS Stream, depending on your needs.
* Fedora ships recent software but maintains each release for only about 13 months. It is suitable for development and testing.
---

> 📝 **Found an error or have a suggestion?** Open an [Issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
