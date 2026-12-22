## 本章小结

Docker 的安全依靠多层机制共同实现，任何一层都可能因漏洞或配置不当而失效。

| 维度 | 关键措施 |
|------|---------|
| **内核隔离** | 及时更新内核、Docker Engine 和 runc；用 Cgroups 限制资源用量；按威胁模型选用 `userns-remap` |
| **守护进程** | 不开放无认证的 TCP 端口，远程访问使用 SSH 或 TLS 双向认证；不把 `docker.sock` 挂载到容器中；优先评估 Rootless 模式 |
| **容器权限** | 以非 root 用户运行；使用 `--cap-drop ALL` 并按需添加能力；启用 `no-new-privileges` 和 `--read-only`；避免 `--privileged` |
| **运行时防护** | 保留默认的 Seccomp 和 AppArmor / SELinux 限制，自定义时以默认配置为基础 |
| **网络隔离** | 将无关应用放在不同的自定义网络中，只发布必要的端口 |
| **镜像安全** | 固定基础镜像的版本和摘要；定期扫描漏洞；保存 SBOM；用 Cosign 或 Notation 签名，并在部署时验证 |

运行不受信任的代码时，应考虑使用 gVisor 或 Kata Containers 进一步隔离。

---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
