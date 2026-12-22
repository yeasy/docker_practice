# Chapter 10. Docker Buildx

Docker Buildx is a CLI plugin that builds images with [BuildKit](10.1_buildkit.md). It keeps the familiar `docker build` workflow and adds features such as multi-platform builds, multi-target builds, and build attestations.

> Buildx has been available since Docker 19.03. BuildKit became the default build engine for Linux images in Docker 23.0. This chapter assumes Docker Engine 29.

## In This Chapter

* [BuildKit](10.1_buildkit.md)
* [Building Images with Buildx](10.2_buildx.md)
* [Building Multi-Platform Images](10.3_multi-arch-images.md)

> **Build attestations and image storage**
> Where attestations are supported, BuildKit adds minimal provenance (`mode=min`) to images by default. Add `--sbom=true` to generate a software bill of materials (SBOM). BuildKit stores both attestations as manifests attached to the **image index**.
> The containerd image store keeps these indexes locally and is the default on fresh installations of Docker Engine 29 and later. The classic image store does not support attestations. After pushing an image, use `docker buildx imagetools inspect` to examine its metadata in the registry without pulling the full image.
