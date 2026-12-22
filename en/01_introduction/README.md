# Chapter 1. Introducing Docker

This chapter introduces Docker through a small web application.

> **Version note.** The examples assume Docker Engine 29.x or later. Fresh installations of Docker Engine 29 use the `containerd` image store by default, replacing the graph drivers in the classic image store. An engine upgraded from an earlier version keeps its existing store until you switch. The new store can keep multi-platform images and attestations, including software bills of materials (SBOMs) and build provenance, on the local machine.

## In This Chapter

* [Quick Start](1.1_quickstart.md) walks through building an image and running a container.
* [What Is Docker?](1.2_what.md) compares containers with virtual machines, introduces the kernel features Docker relies on (namespaces, cgroups, and union file systems), and traces Docker’s development.
* [Why Use Docker?](1.3_why.md) covers Docker’s benefits for consistency, startup time, resource use, delivery, and migration, and describes when Docker may be a poor fit.

## Learning Objectives

By the end of this chapter, you should be able to explain how Docker works and how containers differ from virtual machines, identify the problems Docker addresses and the cases where it fits poorly, and build an image and run a simple application from it.
