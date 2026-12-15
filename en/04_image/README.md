# Chapter 4. Working with Images

An image is one of Docker’s three core components.

To start a container, Docker needs a local copy of its image. If the image is missing, Docker downloads it from a registry.

## In This Chapter

* [Pulling Images from a Registry](4.1_pull.md)
* [Listing Images](4.2_list.md)
* [Removing Local Images](4.3_rm.md)
* [Exploring Image Layers with docker commit](4.4_commit.md)
* [Building Custom Images with a Dockerfile](4.5_build.md)
* [Other Ways to Create Images](4.6_other.md)
* [How Image Storage Works](4.7_internal.md)

> **Version Note: Changes to the Image Storage Backend**
>
> Starting with Docker Engine v29, **fresh installations** use the **containerd image store** by default in place of the classic image store. This architectural change gives Docker full local support for the OCI Image Index and attestations, including native support for build provenance and software bills of materials (SBOMs).
> When you run commands such as `docker buildx build --provenance=mode=min --sbom=true` or use inspection tools such as `docker buildx imagetools inspect` afterward, the local image store can preserve and manage all this metadata alongside the image data. This closes a gap in software supply chain security verification.
