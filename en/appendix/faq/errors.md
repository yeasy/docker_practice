## Troubleshooting Common Errors

The error messages in this table are from Docker Engine 29.x. The wording may differ in earlier versions.

| Error Message / Symptom | Possible Cause | Solution |
| :--- | :--- | :--- |
| `failed to connect to the docker API at unix:///var/run/docker.sock; check if the path is correct and if the daemon is running` (`Cannot connect to the Docker daemon ...` in earlier versions) | The Docker service is not running, or the current context points to another address | Linux: `sudo systemctl start docker`<br>macOS/Windows: Start Docker Desktop<br>Check the current context with `docker context ls` |
| `permission denied while trying to connect to the docker API at unix:///var/run/docker.sock` | The current user lacks permission to access the Docker socket | Temporarily use `sudo docker ...`, or review the risks, run `sudo usermod -aG docker $USER`, and log in again. Membership in the `docker` group is equivalent to root access. In environments with strict security requirements, evaluate rootless mode first. |
| `failed to resolve reference "...": ...: not found`, or `manifest for ... not found: manifest unknown` with the classic image store | The image tag does not exist | Check the spelling of the tag, and verify on Docker Hub that the image has it. |
| `connection refused` when pulling an image | The network or registry is unreachable | Check the network and proxy, or configure a [registry mirror](../../03_install/3.9_mirror.md). |
| `Bind for 0.0.0.0:8080 failed: port is already allocated` | Another container is using the host port | Find the container with `docker ps --filter publish=8080` and stop it, or map a different port (`-p 8081:80`). |
| `failed to bind host port 0.0.0.0:8080/tcp: address already in use` | Another process is using the host port | Find the process with `sudo lsof -i :8080` and stop it if appropriate, or map a different port. |
| `exec /app: exec format error` | The image architecture does not match the host, such as an ARM image on x86, or a script has no shebang | Check the image architecture with `docker image inspect --format '{{.Architecture}}'`. Pull an image for the correct architecture, or build one with `docker buildx`. Start scripts with a line such as `#!/bin/sh`. |
| `exec /entrypoint.sh: no such file or directory`, although the file exists | The script's interpreter or a shared library required by the program is missing | Check that the interpreter in the shebang exists (Alpine does not include `bash` by default), that the script does not use Windows line endings (CRLF), and that the program does not depend on glibc, which Alpine lacks. |
| `iptables: No chain/target/match by that name` | The firewall service was reloaded and removed the rules created by Docker | Restart the Docker service to re-create the rules: `sudo systemctl restart docker`. |
| The container cannot access the internet | The DNS configuration is wrong, or the host firewall blocks forwarding | Follow the steps under [Network Connectivity Problems](../debug.md). |
