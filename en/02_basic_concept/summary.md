## Summary

This chapter introduced three core Docker concepts: images, containers, and repositories.

| Concept | Key Points |
|------|------|
| **What an image is** | A read-only application template that contains everything the application needs to run |
| **Layered storage** | Stacked layers share base layers to save space |
| **Read-only images** | Images cannot change after they are built, ensuring consistency |
| **A pitfall of layers** | Deleting a file only marks it as deleted and does not reduce image size |
| **What a container is** | A running instance of an image, essentially an isolated process |
| **Containers vs. virtual machines** | Containers share a kernel, making them more lightweight but less isolated |
| **Storage layer** | Removing a container deletes its writable layer |
| **Data persistence** | Use a volume or bind mount |
| **Lifecycle** | Tied to the main process (PID 1) |
| **Registry** | A service that stores and distributes images |
| **Repository** | A collection of images for the same software |
| **Tag** | A version identifier that defaults to latest |
| **Docker Hub** | The default public registry |
| **Private registry** | For internal use within an organization. Harbor is recommended |

The next chapter covers [installing Docker](../03_install/README.md) so you can work with [images](2.1_image.md), [containers](2.2_container.md), and repositories.

---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
