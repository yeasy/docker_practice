## Appendix V. Debugging Docker

### Enable Debug Mode

On Linux, add the following to `/etc/docker/daemon.json`, the daemon configuration file. If the file already contains other settings, add only the `debug` entry.

```json
{
  "debug": true
}
```
Send a `SIGHUP` signal to make the daemon reload its configuration. You do not need to restart it.

```bash
$ sudo kill -SIGHUP $(pidof dockerd)
```
dockerd now writes more detailed logs. On distributions that use systemd, view them as follows:

```bash
$ sudo journalctl -u docker.service -f
```
On Docker Desktop, change the configuration on the Docker Engine page in Settings.

### Check the Kernel Logs

The kernel logs usually contain relevant entries when a container process is killed for lack of memory or when a bridge or storage driver fails.

```bash
$ sudo dmesg -T | grep -i 'out of memory'
$ sudo dmesg -T | grep -i -E 'docker|veth|overlay'
```

### When Docker Stops Responding

Send a `SIGUSR1` signal to dockerd. The daemon writes the stacks of all goroutines to a file and logs the file path. The signal does not stop the daemon.

```bash
$ sudo kill -SIGUSR1 $(pidof dockerd)
$ sudo journalctl -u docker.service | grep -i 'goroutine stacks'
```

### Reset Local Docker Data

If you only need to free up space, use the following command first. It removes stopped containers, unused networks, dangling images, and unused build cache. It does not remove volumes by default.

```bash
$ docker system prune
```
On Docker Desktop, you can restore the factory settings from the Troubleshoot page.

On Linux, first check the data directory (`Docker Root Dir`), `Live Restore Enabled` and the running containers.

```bash
$ docker info
$ docker ps
```

Docker and containerd can use [separate data directories](https://docs.docker.com/engine/daemon/#daemon-data-directory), and [live restore](https://docs.docker.com/engine/daemon/live-restore/) can keep containers running even when Docker stops. If the paths are unclear, live restore is enabled, or Kubernetes or another service shares containerd, stop here. Do not stop containerd or delete either directory.

For a full reset on an idle VM dedicated to this lab, [back up the volumes](../08_data/8.1_volume.md) and save the configuration off the VM. Test a restore on a fresh VM and check the application data. Retire the old VM only if all checks pass.

### Troubleshooting Common Problems

#### Container Fails to Start

If a container exits immediately after startup, check its output with `docker logs <container>`. Then use the exit code shown by `docker ps -a` to narrow down the cause.

* **Exit code 1**: The application exited with an error, often because of a configuration error or a missing dependency.
* **Exit code 126**: The command exists but cannot be executed, usually because the file lacks execute permission.
* **Exit code 127**: The command was not found. Check that the program specified by `ENTRYPOINT` or `CMD` exists.
* **Exit code 137**: The main process was terminated by `SIGKILL`. The container may have run out of memory, or it may have been stopped by `docker kill` or a stop timeout. Run the following command. If it prints `true`, the container ran out of memory. Check the application's memory usage and adjust the `--memory` limit.

  ```bash
  $ docker inspect --format '{{.State.OOMKilled}}' <container>
  ```

#### Network Connectivity Problems

##### No Internet Access Inside the Container

1. Inside the container, run `ping 8.8.8.8` to test connectivity and `nslookup docker.com` to test name resolution. Minimal images may not include these tools.
2. If only name resolution fails, check the DNS settings in `/etc/docker/daemon.json`.
3. If both fail, check whether the host firewall (iptables, nftables, or firewalld) blocks forwarded packets.

##### Port Mapping Doesn't Work

1. Run `docker port <container>` to check the mapping and `sudo ss -tnlp` to check that the host port is listening.
2. Make sure the application in the container listens on `0.0.0.0`, not `127.0.0.1`. If it listens on `127.0.0.1`, only processes in the same network namespace can reach it, and the port mapping has no effect.

#### Image Pull Fails

* **connection refused**: Check your network and proxy settings.
* **not found**: Check the spelling of the image name and tag.
* **EOF or timeout**: The network connection is unstable. Retry, or configure a [registry mirror](../03_install/3.9_mirror.md).
