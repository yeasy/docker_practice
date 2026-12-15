# Revision History

* 1.9.2 2026-05-16
  * Updated the Docker ecosystem overview and maintenance status in the chapters on Fedora CoreOS, Podman, containerd, and related topics
  * Corrected factual errors about images and addressed issues with sample TLS keys and other problems found in subsequent reviews

* 1.9.1 2026-05-08
  * Replaced the unreliable Chromium snap installation on Ubuntu runners with `browser-actions/setup-chrome`
  * Corrected the Docker Engine 29 date, TLS protocol details, and examples of health checks and interactive debugging

* 1.9.0 2026-05-02
  * Updated version information for Docker Engine 29, nginx, MySQL 8.4 LTS, Node.js 22 LTS, and Kubernetes
  * Added coverage of ipvlan, nftables, the Gateway API, Docker Scout, image security, and supply chain security
  * Updated outdated information on Docker Hub rate limits, the etcdctl API, Compose health checks, Docker Debug, and related topics

* 1.8.0 2026-04-27
  * Completed the Dockerfile instruction reference and corrected chapter numbering, heading levels, code blocks, and table formatting throughout the book
  * Added a workflow to publish preview PDFs automatically and fixed mdpress port and export settings

* 1.7.5 2026-04-05
  * Replaced defunct AtomHub mirrors with working alternatives

* 1.7.4 2026-03-31
  * Fixed heading levels

* 1.7.3 2026-03-29
  * Fixed URL encoding for Wikipedia links

* 1.7.2 2026-03-28
  * Corrected outdated information and faulty assumptions in the chapters on macOS, Windows, Compose, and Kubernetes
  * Trimmed out-of-scope networking material and explained key limitations of bind mounts, tmpfs, and port mapping
  * Standardized heading levels for numbered sections and removed scattered reference sections at the end of the main text
  * Added ignore rules for generated files to prevent accidental commits of `.mdpress` and local HTML exports

* 1.7.1 2026-03-28
  * Aligned the appendix landing page with the table of contents and added missing links to the learning path
  * Reorganized the resources page to link consistently to official primary sources
  * Improved navigation in Appendix 2 to make popular images easier to find

* 1.7.0 2026-03-25
  * Simplified the CI workflow by removing the legacy vuepress build and standardizing on mdpress
  * Upgraded the etcd cluster example from v3.4.0 to v3.5.17
  * Switched the npm mirror to npmmirror.com and upgraded PHP to 8.3
  * Removed the deprecated Compose version field
  * Upgraded all CI Actions to their latest versions

* 1.6.1 2026-02-28
  * Corrected the explanation of how `--mount` and `-v` differ for volumes and revised the volume management instructions
  * Expanded the explanation of Docker Hub rate limits to distinguish the pull rate limit from the abuse rate limit
  * Strengthened security warnings to emphasize that membership in the docker group grants root-equivalent privileges
  * Documented the default behavior of the containerd image store in Docker Engine v29 and of BuildKit provenance attestations

* 1.6.0 2026-02-20
  * Standardized on `docker compose` (V2) throughout the book and added migration instructions for V1 users
  * Fixed numerous formatting errors and added indexes and cross-references linking the appendixes and main text in both directions
  * Updated compatibility notes for Kubernetes 1.35 and guidance on runtime environments

* 1.5.4 2026-02-15
  * Removed combine.py
  * Fixed several issues


* 1.5.3 2026-02-15
  * Fixed incorrect image paths in the CI workflow
  * Fixed path matching in the CODEOWNERS file
  * Updated the version number in the project configuration

* 1.5.0 2026-02-05
  * Restructured the chapter directories (01-15)
  * Added support for Docker Engine v29.x
  * Simplified image paths in the documentation

* 1.4.0 2026-01-11
  * Added full support for Docker Engine v29
  * Updated Docker Compose to v2.40.x
  * Updated the Kubernetes chapters for version 1.35
  * Removed references to BuildKit as experimental now that it is the stable default builder
  * Added coverage of Docker Scout and Docker Init
  * Updated registry mirror settings
  * Added a CentOS end-of-life warning and recommended Rocky Linux or AlmaLinux
  * Expanded the chapters on security and underlying architecture

* 1.3.0 2021-12-31
  * Added full support for Docker v20.10
  * Added coverage of Docker Compose v2
  * Docker Hub automated builds became a paid feature

* 1.2.0 2020-12-20
  * Fixed errors

* 1.1.0 2019-12-31
  * Added full support for Docker v19.03
  * Added coverage of `BuildKit`
  * Added instructions for using `docker buildx`
  * Added instructions for using `docker manifest`
  * Removed `Ubuntu 14.04`, `Debian 8`, and `Debian 7`

* 1.0.0: 2018-12-31
  * Added full support for Docker v18.x
  * Added instructions for debugging Docker
  * Corrected errors

* 0.9.0: 2017-12-31
  * Last release to support v1.13.x

* 0.9.0-rc2: 2017-12-10

  * Added links to Chinese-language Docker resources
  * Added an introduction to `Drone`, a Docker-based CI/CD tool
  * Added coverage of `docker secret`
  * Added coverage of `docker config`
  * Added coverage of `LinuxKit`

  * Updated the `CoreOS` chapter
  * Updated the `etcd` chapter for version 3.x

  * Removed the `links` directive from the `Docker Compose` section

  * Replaced `docker daemon` with `dockerd`
  * Replaced `docker ps` with `docker container ls`
  * Replaced `docker images` with `docker image ls`

  * Revised some of the wording in the `Installing Docker` section

  * Removed legacy and erroneous files
  * Improved text formatting
  * Adjusted the directory structure
  * Corrected logical errors in the text
  * Fixed links that returned `404` errors

* 0.9.0-rc1: 2017-11-29

  * Revised the content for the latest version (v17.09)

  * Added coverage of `Dockerfile` `multistage builds`, introduced in `Docker 17.05`
  * Added an introduction to the `docker exec` subcommand
  * Introduced the `docker` management subcommands `container`, `image`, `network`, and `volume`
  * Added instructions for installing Docker on a `Raspberry Pi single-board computer`
  * Added coverage of the `OverlayFS` storage driver for Docker

  * Updated installation instructions for `Docker CE` `v17.x`
  * Updated the `Docker Networking` section
  * Updated `Docker Machine` coverage for version 0.13.0
  * Updated `Docker Compose` coverage for file format version 3

  * Replaced coverage of `Docker Swarm` with `Swarm mode`, introduced in `Docker 1.12.0`
  * Removed the `--link` option from `docker run` examples

  * Streamlined the `Docker Registry` section

  * Replaced `-v` with `--mount` in `docker run` examples

  * Fixed links that returned `404` errors
  * Improved text formatting
  * Added support for offline reading

* 0.8.0: 2017-01-08

  * Corrected the text
  * Revised installation and usage instructions for the latest version (1.12)
  * Expanded the appendixes

* 0.7.0: 2016-06-12

  * Updated commands for the latest version
  * Corrected several descriptions

* 0.6.0: 2015-12-24

  * Expanded coverage of the Machine project
  * Fixed several bugs

* 0.5.0: 2015-06-29

  * Added coverage of the Compose project
  * Added coverage of the Machine project
  * Added coverage of the Swarm project
  * Expanded coverage of the Kubernetes project
  * Added coverage of the Mesos project

* 0.4.0: 2015-05-08

  * Added coverage of the Etcd project
  * Added coverage of the Fig project
  * Added coverage of the CoreOS project
  * Added coverage of the Kubernetes project

* 0.3.0: 2014-11-25

  * Completed the chapter on repositories
  * Rewrote the security chapter
  * Corrected the discussion of architecture, namespaces, control groups, file systems, container formats, and related topics in the chapter on implementation details
  * Added an introduction to common repositories and images
  * Added an introduction to Dockerfiles
  * Revised the formatting of mixed Chinese and English text
  * Refined the wording
  * Published the Traditional Chinese edition on the zh-Hant branch

* 0.2.0: 2014-09-18

  * Rewrote the introduction and chapters on basic concepts, installation, images, containers, repositories, data management, networking, and related topics based on the official documentation
  * Added a chapter on implementation details
  * Added chapters with a command reference and links to resources
  * Made other corrections

* 0.1.0: 2014-09-05

  * Added the initial content
  * Fixed typos and awkward wording
