## 本章小结

本章介绍了容器网络的类型、名称解析、对外发布和隔离：

| 概念 | 要点 |
|------|------|
| **DNS 配置** | 自定义网络使用内嵌 DNS 解析容器名；默认 bridge 网络不支持 |
| **网络类型** | bridge（默认）、host、none、overlay、macvlan、ipvlan |
| **自定义网络** | 推荐使用，可单独设置参数，可随时连接或断开容器 |
| **容器互联** | 同一自定义网络内用容器名直接访问，不需要发布端口 |
| **端口映射** | `-p 宿主机端口:容器端口` 默认对所有地址开放，本机服务绑定 `127.0.0.1` |
| **防火墙** | ufw 不限制已发布的端口；用 `DOCKER-USER` 链限制来源 |
| **网络隔离** | 不同 bridge 网络之间默认隔离，容器可以同时接入多个网络 |
| **Overlay 网络** | 基于 VXLAN 跨主机通信，依赖 Swarm，数据默认不加密 |
| **--link** | 在默认 bridge 网络上已弃用，使用自定义网络替代 |

### 延伸阅读

- [配置 DNS](9.1_dns.md)：自定义 DNS 设置
- [网络类型](9.2_network_types.md)：Bridge、Host、None 等网络模式
- [自定义网络](9.3_custom_network.md)：创建和管理自定义网络
- [容器互联](9.4_container_linking.md)：容器间通信方式
- [外部访问容器](9.5_port_mapping.md)：端口发布与防火墙
- [网络隔离](9.6_network_isolation.md)：网络划分与跨网络通信
- [高级网络配置](9.7_advanced_networking.md)：Overlay 网络与 Compose 服务发现
- [EXPOSE 指令](../07_dockerfile/7.9_expose.md)：在 Dockerfile 中声明端口
- [Compose 网络](../11_compose/11.5_compose_file.md)：Compose 中的网络配置
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/docker_practice/issues) 或 [PR](https://github.com/yeasy/docker_practice/pulls)。
