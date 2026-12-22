# Chapter 4. Working with Images

An image is one of Docker’s three core concepts.

To start a container, Docker needs a local copy of its image. If the image is missing, Docker downloads it from a registry.

## In This Chapter

* [Pulling Images from a Registry](4.1_pull.md)
* [Listing Images](4.2_list.md)
* [Removing Local Images](4.3_rm.md)
* [Exploring Image Layers with docker commit](4.4_commit.md)
* [Building Custom Images with a Dockerfile](4.5_build.md)
* [Other Ways to Create Images](4.6_other.md)
* [How Image Storage Works](4.7_internal.md)

> **Version Note: Image Storage**
>
> Starting with Docker Engine 29, **fresh installations** use the **containerd image store** by default. Installations upgraded from an earlier version keep the classic image store until you switch. The containerd image store can keep multi-platform images locally, along with the provenance attestations and software bills of materials (SBOMs) attached at build time. It also changes what an image ID means and how disk usage is calculated, as explained in [4.2 Listing Images](4.2_list.md). The sample output in this chapter assumes the containerd image store.
