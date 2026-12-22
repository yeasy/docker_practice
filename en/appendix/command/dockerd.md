## Daemon Commands — dockerd

### Usage Notes

`dockerd` options vary by version. Refer to the output of `dockerd --help` on the target machine.

Put persistent settings in the `daemon.json` configuration file. The daemon fails to start if the same option appears both on the command line and in the configuration file. After you edit the file, you can run `dockerd --validate --config-file=/etc/docker/daemon.json` to check it before restarting the daemon.

### Common Options for Docker Engine 29.x

* `--config-file="/etc/docker/daemon.json"` specifies the path to the daemon configuration file.
* `--validate` checks the configuration file and exits without starting the daemon.
* `--data-root=""` sets the Docker data directory. The default is `/var/lib/docker`. With the containerd image store, images and container snapshots are stored in `/var/lib/containerd` by default, and this option does not affect them.
* `-H, --host=[]` specifies the address on which the daemon listens (Unix socket or TCP).
* `-D, --debug` enables debug mode.
* `-l, --log-level="debug|info|warn|error|fatal"` sets the log level. The default is `info`.
* `-G, --group=""` specifies the group that owns the Unix socket. The default is `docker`.
* `--containerd=""` specifies the containerd gRPC address.
* `--exec-opt=[]` sets runtime execution options, such as the cgroup driver.
* `--default-ulimit=[]` sets default ulimit values for containers.
* `--dns=[]` / `--dns-search=[]` / `--dns-opt=[]` configure DNS for containers.
* `--registry-mirror=[]` specifies the address of a Docker Hub mirror.
* `--insecure-registry=[]` allows access to the specified registry over HTTP or with an untrusted certificate.
* `--firewall-backend=""` selects the firewall backend, `iptables` or `nftables` (`nftables` support is experimental).
* `--iptables=true|false` / `--ip-forward=true|false` / `--ip-masq=true|false` control whether Docker manages firewall rules, enables IP forwarding, and enables IP masquerading for the default bridge network. All are enabled by default.
* `--ipv6=true|false` enables IPv6 on the default bridge network. It is disabled by default. For user-defined networks, use `docker network create --ipv6`.
* `-s, --storage-driver=""` / `--storage-opt=[]` specify the storage driver and its options.
* `--log-driver=""` / `--log-opt=[]` specify the container logging driver and its options. The default driver is `json-file`.
* `--authorization-plugin=[]` specifies an authorization plugin.
* `--selinux-enabled=true|false` enables SELinux integration, subject to the distribution's policies.
* `--userns-remap=...` configures user namespace remapping.
* `--tls` / `--tlscacert` / `--tlscert` / `--tlskey` / `--tlsverify` configure TLS. Enable `--tlsverify` when the daemon listens on a TCP address.

### Removed Options

The following options from older tutorials have been removed. If you use them with 29.x, the daemon fails to start.

* `-g, --graph` was removed in version 23.0. Use `--data-root` instead.
* `--cluster-store` / `--cluster-advertise` / `--cluster-store-opt` were removed in version 23.0.
* `--disable-legacy-registry` was removed in version 19.03.

### References

* [Official documentation](https://docs.docker.com/reference/cli/dockerd/)
