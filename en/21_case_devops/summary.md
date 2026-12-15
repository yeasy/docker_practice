## Chapter Summary

This chapter walked through a complete DevOps workflow, from committing code and running automated tests to building images, deploying applications, and releasing software.

When implementing this workflow, focus on the following principles:

* **Immutable artifacts**: Use the same artifact (image) across environments. Identify each version with a commit hash or a similar identifier.
* **Least privilege and secret management**: Grant the CI platform only the permissions it needs. Store sensitive information as secrets and rotate them regularly.
* **Pipeline observability and rollback**: Retain logs and artifacts for critical steps so you can quickly diagnose failed releases and roll them back.
* **Consistent development environments**: Use Dev Containers or Compose to set up development containers and reduce “it works on my machine” problems.

Choose an area to explore further based on your team’s current setup:

* If you already use GitHub, start by refining your GitHub Actions caching, artifact management, and release strategies.
* If you run your own infrastructure, combine a private registry, Kubernetes, and GitOps tools to improve deployment and auditing.
---

> 📝 **Found an error or have a suggestion?** Open an [Issue](https://github.com/yeasy/docker_practice/issues) or submit a [PR](https://github.com/yeasy/docker_practice/pulls).
