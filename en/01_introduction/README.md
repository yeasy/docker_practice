# Chapter 1. Introducing Docker

This chapter introduces Docker through a small web application.

> **Version note.** The examples assume Docker Engine 29.x or later. Fresh installations of Docker Engine 29 use the `containerd` image store by default, replacing the graph drivers in the classic image store. The new store can keep multi-platform images and attestations, including software bills of materials (SBOMs) and build provenance, on the local machine.

## In This Chapter

* [Quick Start](1.1_quickstart.md) walks through building an image and running a container.
* [What Is Docker?](1.2_what.md) traces Docker’s development, explains how it changed software delivery, and introduces namespaces, cgroups, union file systems, and `containerd`.
* [Why Use Docker?](1.3_why.md) compares containers with virtual machines in terms of startup time, resource use, and deployment. It also examines the role of containers in DevOps and microservices.

## Learning Objectives

By the end of this chapter, you should be able to explain how Docker works, identify the development and operational problems it addresses, and run a simple application in a container.
