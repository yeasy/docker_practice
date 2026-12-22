# Chapter 15. etcd

etcd is a distributed key-value store commonly used for configuration data and service discovery. Kubernetes also uses it to store cluster state. This chapter covers the characteristics of etcd, installation, clustering, and the command-line tools.

> **Version note:** This chapter is based on etcd 3.7, and the examples use v3.7.5. The etcd project maintains the three most recent minor versions: 3.7, 3.6, and 3.5. Support for 3.4 ended in June 2026. For other versions, see the [etcd releases page](https://github.com/etcd-io/etcd/releases).

## Chapter Contents

* [Introduction](15.1_intro.md)
* [Installation](15.2_install.md)
* [Clustering](15.3_cluster.md)
* [Using etcdctl](15.4_etcdctl.md)
