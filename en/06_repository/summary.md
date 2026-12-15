## Summary

This chapter covered using Docker Hub, setting up a private registry, and working with enterprise solutions such as Nexus 3.

| Feature | Description |
|------|------|
| **Official images** | Preferred as base images |
| **Pull limits** | 100 pulls per 6 hours for anonymous users, 200 per 6 hours for signed-in users |
| **Security** | Enable two-factor authentication (2FA) and use an access token |
| **Automation** | Webhooks are supported. Automated builds are deprecated. Use CI to build and push images instead. |

### Further Reading

- [Private Registries](6.2_registry.md): Set up your own registry
- [Registry Mirrors](../03_install/3.9_mirror.md): Speed up downloads
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
