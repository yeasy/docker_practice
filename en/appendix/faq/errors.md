## Troubleshooting Common Errors

| Error Message / Symptom | Possible Cause | Solution |
| :--- | :--- | :--- |
| `Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?` | The Docker service is not running | Linux: `sudo systemctl start docker`<br>Mac/Win: Start Docker Desktop |
| `permission denied while trying to connect to the Docker daemon socket` | The current user lacks permission to access the Docker socket | Temporarily use `sudo docker ...`, or review the risks, run `sudo usermod -aG docker $USER`, and log in again. Membership in the `docker` group grants root-level privileges. In environments with strict security requirements, evaluate rootless mode first. |
| `manifest for ... not found: manifest unknown` | The image tag does not exist | Check Docker Hub to verify that the tag exists for the image and that you spelled it correctly. |
| `connection refused` (pulling an image) | The network or image registry is unreachable | Check the network and configure a [registry mirror](../../03_install/3.9_mirror.md). |
| `Bind for 0.0.0.0:8080 failed: port is already allocated` | The port is already in use | Identify the process using the port (`lsof -i:8080`) and terminate it, or map a different host port (`-p 8081:80`). |
| `exec user process caused "exec format error"` | Architecture mismatch, such as running an ARM image on x86 | Use `docker buildx` to build a multi-architecture image, or pull an image for the correct architecture. |
| `standard_init_linux.go:211: exec user process caused "no such file or directory"` | An interpreter or required library is missing | Check the shebang at the start of the `ENTRYPOINT`/`CMD` script (`#!/bin/sh` vs. `#!/bin/bash`), or check whether the binary has missing dependencies. Alpine images often lack glibc. |
| `iptables: No chain/target/match by that name` | Firewall rules are missing or conflicting | Restart the Docker service to reset the iptables chains with `sudo systemctl restart docker`. |
| The container cannot access the internet | DNS configuration or forwarding problem | Check the DNS settings in `/etc/docker/daemon.json`. |
