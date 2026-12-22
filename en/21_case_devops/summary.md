## Summary

**A pipeline builds an image once, and every environment deploys that same image.**

* Identify image versions by commit hash so that you can trace them, and keep each environment's configuration outside the image.
* Pin third-party actions to full commit SHAs, give pipelines read-only permissions by default, and supply secrets through the platform's secret store.
* A runner that can access the Docker socket or run in privileged mode can take control of the host. Use it only for trusted code.
* Development containers run with Compose or Dev Containers give the whole team the same toolchain and system dependencies.
* With multistage builds, final images for Go and Rust applications contain only what they need to run. Database images need volumes, initialization scripts, and health checks.
---

> 📝 **Found an error or have a suggestion?** Open an [Issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
