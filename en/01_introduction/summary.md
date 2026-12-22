## Summary

**Docker packages an application and its dependencies as an image, so development, testing, and production all run the same artifact.**

- The basic workflow is to describe an image in a Dockerfile, build it with `docker build`, and start a container with `docker run`.
- Containers share the host kernel and rely on namespaces, cgroups, and union file systems for isolation, resource limits, and layered storage. They typically start faster and use fewer resources than virtual machines but provide weaker isolation.
- Docker helped standardize container formats and runtimes through the OCI and encouraged the growth of a broader ecosystem.
- Images simplify continuous delivery, migration, and microservice deployment. Workloads that need strong isolation or a special kernel, traditional Windows applications, and desktop applications are often better served by other options.

---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
