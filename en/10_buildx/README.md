# Chapter 10. Docker Buildx

Docker Buildx is a CLI plugin that builds images with [BuildKit](10.1_buildkit.md). It extends the familiar `docker build` workflow with features such as multi-platform builds.

> Buildx has been available since Docker 19.03. BuildKit became the default build engine in Docker v23.0. For the most complete Buildx feature support, use Docker v29 or later.

## In This Chapter

* [BuildKit](10.1_buildkit.md)
* [Building Images with Buildx](10.2_buildx.md)
* [Building Multi-Platform Images](10.3_multi-arch-images.md)

> **Build attestations and image storage**
> BuildKit generates minimal provenance (`mode=min`) by default. Add `--sbom=true` to generate a software bill of materials (SBOM). BuildKit stores both attestations as manifests attached to the **image index**.
> The containerd image store supports these indexes locally and is the default on fresh installations of Docker Engine 29 and later. The classic image store cannot preserve these attestations. Use `docker buildx imagetools inspect` to examine metadata in a registry without pulling the full image.
