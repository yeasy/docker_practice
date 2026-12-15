# Docker Practice

Start with a single container, deploy a multi-service application with Compose, and learn how Kubernetes orchestrates containers.

**[Read online](https://baohua.ai/books/docker_practice/en/)** · [Chinese edition](https://baohua.ai/books/docker_practice/) · [GitBook (Chinese)](https://yeasy.gitbook.io/docker_practice) · [Contents](https://github.com/yeasy/docker_practice/blob/master/en/SUMMARY.md) · [English PDF preview](https://github.com/yeasy/docker_practice/releases/download/preview-pdf/docker_practice-en.pdf) · [Chinese PDF preview](https://github.com/yeasy/docker_practice/releases/download/preview-pdf/docker_practice.pdf) · [Further reading](#further-reading)

## Where to Start

- **[New to Docker?](01_introduction/1.1_quickstart.md)** Install Docker, build an image, and run your first container.
- **[Deploying several services?](11_compose/11.3_usage.md)** Use Compose to start Flask and Redis together.
- **[Learning container orchestration?](13_kubernetes_concepts/13.5_practice.md)** Set up a cluster with kind, deploy Nginx, and watch a rolling update.

[Appendix VIII](appendix/learning_roadmap.md) offers a study plan with exercises and self-assessments.

## About This Book

This book assumes a basic knowledge of Linux. It also serves as a reference for developers and operators who work with containers. The examples use [Docker Engine 29.x](https://docs.docker.com/engine/release-notes/29/).

<img src="../_images/open-source-cover.jpg" width="150" alt="Cover of the open-source edition of Docker Practice">

<a name="zheng-shi-chu-ban"></a>
<a name="jin-jie-yue-du"></a>

## Further Reading

**Docker Container Technology in Action, 4th edition**

The published Chinese edition covers selected topics in more depth.

[JD Books](https://item.jd.com/15245456.html) · [Douban Read](https://read.douban.com/ebook/685863553/) · [China Machine Press](https://ebooks.cmpbook.com/detail?id=28975)

<img src="_images/docker_primer4.jpg" width="165" alt="Cover of Docker Container Technology in Action, 4th edition">

<details>

<summary>Reading paths by role</summary>

| Role | Chapters | Goal |
|------|----------|------|
| **New systems administrator** | 1–6 | Understand containers and perform routine operations. |
| **Developer** | 1–8, then 11 | Build and deploy containerized applications. |
| **DevOps engineer** | 1–11, 13–14, and 18–21 | Orchestrate containers and automate deployment. |
| **Architect** | 1–6, 12–17, and 18–19 | Design container infrastructure for high availability and performance. |

</details>

## How the Book Is Organized

- **Part I (Chapters 1–6)** introduces [Docker](01_introduction/README.md) and shows how to work with images, containers, and repositories.
- **Part II (Chapters 7–11)** covers [Dockerfile instructions](07_dockerfile/README.md), custom images, storage, networking, Buildx, and Compose.
- **Part III (Chapters 12–17)** explains [how Docker works](12_implementation/README.md) and introduces Kubernetes, etcd, cloud services, and tools such as Podman.
- **Part IV (Chapters 18–21)** covers [container security](18_security/README.md), monitoring, and logging, with practical examples for operating systems and CI/CD.

## Related Books

- [Forward Deployed Engineering Guide](https://baohua.ai/books/forward_deployed_engineering_guide/en/) covers how to deploy, audit, and operate systems using containers, Kubernetes, GitOps, infrastructure as code, supply chain security, observability, and service level objectives.

<details>

<summary>More books in the series</summary>

- [Harness Engineering Guide](https://baohua.ai/books/harness_engineering_guide/en/) covers deployment and isolation with containers in AI agent infrastructure.
- [AI Security Guide](https://baohua.ai/books/ai_security_guide/en/) examines how container security applies to AI systems.
- [Blockchain Guide](https://baohua.ai/books/blockchain_guide/en/) explains how to run blockchain nodes in containers.

</details>

## Feedback and Contributions

To report an error or suggest an improvement, [open an issue](https://github.com/yeasy/docker_practice/issues/new/choose). To help maintain the book, see [Contributing](CONTRIBUTING.md).

[Revision history](CHANGELOG.md) · [Contributors](https://github.com/yeasy/docker_practice/graphs/contributors)

<details>

<summary>Local preview and PDF</summary>

Run the following command from the repository root and open the [local preview](http://127.0.0.1:9000/). The page reloads when you save a file.

```bash
docker compose up -d --wait
```

By default, Compose pulls the latest stable mdPress image (`ghcr.io/yeasy/mdpress:latest`) from the [GitHub Container Registry](https://github.com/yeasy/mdpress/pkgs/container/mdpress). If the image is already cached, use `docker compose up -d --wait --pull never` to start the preview offline. Run `docker compose down` when you finish.

On macOS, you can also install mdPress directly and use the same preview address. We verified language switching with `mdpress serve` in mdPress 0.23.1. The Homebrew command for that version is `mdpress-cli serve`.

```bash
brew install --cask yeasy/tap/mdpress-cli
mdpress-cli serve
```

Both PDF previews track the default branch. For the latest stable edition, see [Releases](https://github.com/yeasy/docker_practice/releases/latest).

</details>

<details>

<summary>Support the project</summary>

To support the project, scan the code below.

<p align="center">
<img width="200" src="_images/donate.jpeg" alt="Donation QR code">
</p>

</details>

<details>

<summary>Star history</summary>

<p align="center">
  <a href="https://star-history.com/#yeasy/docker_practice&Date">
    <img src="https://api.star-history.com/svg?repos=yeasy/docker_practice&type=Date" alt="GitHub stars over time">
  </a>
</p>

</details>

## License

This book is available under the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) license.

You may share and adapt the material for noncommercial purposes with attribution. You must distribute adaptations under the same license.
