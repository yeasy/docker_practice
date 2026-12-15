## Appendix 5: Debugging Docker

### Enable Debug Mode

Add the following to daemon.json, the dockerd configuration file, located in /etc/docker/ by default:

```json
{
  "debug": true
}
```
Restart the daemon.

```bash
$ sudo kill -SIGHUP $(pidof dockerd)
```
dockerd now logs more information for analysis.

### Check the Kernel Logs

```bash
$ sudo dmesg |grep dockerd
$ sudo dmesg |grep runc
```

### When Docker Stops Responding

You can use `kill` to signal the dockerd process to dump its stack traces.

```bash
$ sudo kill -SIGUSR1 $(pidof dockerd)
```

### Reset Local Docker Data

*Warning: This operation removes all local Docker data, including images and containers.*

For a safer alternative, try cleaning up with the following command first:

```bash
$ docker system prune
```
If you simply want to restore the factory settings, Docker Desktop also provides an option to do so.

Consider deleting the Docker data directory only after you've confirmed that you want to discard all local images, containers, volumes, and build cache, stopped the Docker service, and backed up or exported your data:

```bash
$ sudo systemctl stop docker containerd
$ sudo cp -a /var/lib/docker /var/lib/docker.backup
$ sudo rm -rf /var/lib/docker
$ sudo systemctl start docker
```

### Troubleshooting Common Problems

#### Container Fails to Start

If a container exits immediately after startup, use `docker logs` to find out why.

* **Exit Code 1**: Application error, usually caused by a configuration error or a missing dependency.
* **Exit Code 137**: Out of memory (OOM). The container ran out of memory, and the kernel killed it.
  * Check the host's memory.
  * Adjust the container's memory limit (`--memory`).
* **Exit Code 127**: Command not found. The command specified by `ENTRYPOINT` or `CMD` may be missing.

#### Network Connectivity Problems

##### No Internet Access Inside the Container

1. Check Docker's DNS configuration (`/etc/docker/daemon.json`).
2. Check whether the host firewall (iptables/firewalld) blocks packet forwarding.
3. Inside the container, run `ping 8.8.8.8` to test connectivity and `nslookup google.com` to test DNS.

##### Port Mapping Doesn't Work

1. Check whether the application is listening on the correct container port. Run `netstat -tunlp` on the host or `docker exec <container> netstat -tunlp`.
2. Make sure the application listens on `0.0.0.0` rather than `127.0.0.1`.
   * If the application listens on `127.0.0.1`, only processes inside the container can access it. External requests can't reach it even if you publish the port on the host.

#### Image Pull Fails

* **connection refused**: Check your network or proxy settings.
* **image not found**: Check the spelling of the image name and tag.
* **EOF / timeout**: The network connection is unstable. Try configuring a registry mirror.
