## Summary

This chapter covered Docker Hub, running a private registry with Docker Registry, and managing images and packages together with Nexus 3.

| Topic | Key Point |
|------|------|
| **Choosing images** | Prefer official images |
| **Pull limits** | 100 pulls per 6 hours for anonymous users, 200 per 6 hours for Personal accounts |
| **Account security** | Enable 2FA, log in with an access token, and pass the token through standard input |
| **Automation** | Webhooks are available. Automated builds are deprecated, so build and push images with CI |
| **Local experiments** | `registry:3` has no authentication or TLS by default, so bind it only to `127.0.0.1` |
| **Access from multiple hosts** | Configure TLS and `htpasswd` authentication for the registry, and have clients trust your CA |
| **Nexus 3** | Enable the Docker Bearer Token Realm, grant permissions per repository, and provide HTTPS through NGINX |

### Further Reading

- [Registry Mirrors](../03_install/3.9_mirror.md): Speed up downloads
- [Pulling Images](../04_image/4.1_pull.md): Using tags and digests
---

> To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues) or [submit a pull request](https://github.com/yeasy/docker_practice/pulls).
