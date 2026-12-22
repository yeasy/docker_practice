## Summary

**An image is a read-only template, a container is a running instance of an image, and a registry stores and distributes images.**

| Concept | Key Points |
|------|------|
| **Image** | Consists of read-only layers and runtime settings, without a kernel. Multiple images can share base layers |
| **Layered storage** | Deleting a file in a later layer only hides it and does not reduce the image size |
| **Image identifiers** | A tag can point to a different image over time, so pin production images by digest |
| **Container** | An isolated process that shares the host kernel. Overhead is lower than for a virtual machine, but isolation is weaker |
| **Data persistence** | Removing a container deletes its writable layer. Keep persistent data in a volume or bind mount |
| **Lifecycle** | A container stops when its main process (PID 1) exits |
| **Registries and repositories** | A registry holds repositories, and tags distinguish versions within a repository. The default tag is `latest` |
| **Public and private registries** | Docker Hub is the default public registry. Organizations can use Harbor or a cloud provider’s service |
| **Image security** | Prefer official images, sign by digest, and scan regularly for vulnerabilities |

The next chapter explains how to [install Docker](../03_install/README.md).

---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
