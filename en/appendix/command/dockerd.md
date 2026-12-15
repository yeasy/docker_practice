## Server Command - dockerd

### Usage Notes

`dockerd` options vary by version. Start by running `dockerd --help` on the target machine. Use `daemon.json` as the primary location for persistent settings.

### Common Options for Docker Engine 29.x

* `--config-file="/etc/docker/daemon.json"` specifies the path to the daemon configuration file.
* `--data-root=""` sets the Docker data directory (default `/var/lib/docker`).
* `-H, --host=[]` specifies the address on which the daemon listens (Unix socket or TCP).
* `-D, --debug` enables debug logging.
* `-l, --log-level="debug|info|warn|error|fatal"` sets the log level.
* `--group=""` specifies the group that owns the Unix socket (default `docker`).
* `--containerd=""` specifies the containerd socket.
* `--exec-opt=[]` sets runtime execution options, such as the cgroup driver.
* `--default-ulimit=[]` sets default ulimit values for containers.
* `--dns=[]` / `--dns-search=[]` / `--dns-opt=[]` configure DNS.
* `--registry-mirror=[]` specifies the address of a registry mirror.
* `--insecure-registry=[]` allows access to an insecure registry.
* `--iptables=true|false` / `--ip-forward=true|false` / `--ip-masq=true|false` control network forwarding and NAT rules.
* `--ipv6=true|false` enables IPv6.
* `--storage-driver=""` / `--storage-opt=[]` specify the storage driver and its options.
* `--log-driver=""` / `--log-opt=[]` specify the container logging driver and its options.
* `--authorization-plugin=[]` specifies an authorization plugin.
* `--selinux-enabled=true|false` enables SELinux integration, subject to the distribution's policies.
* `--userns-remap=...` configures user namespace remapping.
* `--tls` / `--tlscacert` / `--tlscert` / `--tlskey` / `--tlsverify` configure TLS security settings.

### Legacy Options

The following options have been removed or are no longer recommended.

* `--graph` should be replaced with `--data-root`.
* `--cluster-store` / `--cluster-advertise` / `--cluster-store-opt` have been removed.
* `--disable-legacy-registry` has been removed.

### References

* [Official documentation](https://docs.docker.com/reference/cli/dockerd/)
