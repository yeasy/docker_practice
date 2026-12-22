## 附录八：Docker 学习路线图与知识体系

本附录给出学习 Docker 的分阶段路线、知识点依赖关系、认证考试说明和常见面试题。

### 学习阶段划分

学习 Docker 可以分为四个阶段。文中的时间是粗略估计，可按自己的基础和每周可用的时间调整。

#### 第一阶段：基础入门（第 1～2 周）

**学习目标：**

- 理解容器化的基本概念
- 能够运行、管理基本的容器
- 了解镜像和仓库的基本操作

**核心内容：**
```text
Docker 简介
├── 为什么需要 Docker
├── 容器与虚拟机的区别
└── Docker 的三大核心概念
    ├── 镜像（Image）
    ├── 容器（Container）
    └── 仓库（Repository）

基础命令
├── docker run / create / start / stop / rm
├── docker ps / logs / exec / inspect
├── docker pull / push / tag
└── docker build -t

Docker 安装配置
├── Linux 平台安装
├── macOS 和 Windows 安装
├── 镜像加速器配置
└── 权限和用户配置
```
**学习资源：**

- [Docker 官方学习路径](https://docs.docker.com/learn/)
- 本书入门篇的第 1～3 章：Docker 简介、基本概念与安装
- [Docker CLI 参考](https://docs.docker.com/reference/cli/docker/)

**时间投入：**

- 理论学习：3～4 小时
- 实操练习：8～10 小时

**验证学习成果：**

完成以下任务，说明已经掌握基础操作：

1. 运行 Nginx 官方镜像，将端口映射到 8080，访问 `http://localhost:8080`；
2. 用 `docker exec` 进入容器，修改首页内容；
3. 编写 Dockerfile，将修改后的首页打包为新镜像；
4. 将镜像推送到 Docker Hub（需要注册账户）。

#### 第二阶段：核心开发（第 3～6 周）

**学习目标：**

- 掌握 Dockerfile 编写
- 能够构建自己的应用镜像
- 理解数据管理和网络配置
- 熟悉 Docker Compose 编排

**核心内容：**
```text
Dockerfile 指令详解
├── FROM / RUN / COPY / ADD
├── WORKDIR / ENV / ARG
├── EXPOSE / CMD / ENTRYPOINT
├── VOLUME / USER / HEALTHCHECK
└── 最佳实践和性能优化
    ├── 分层缓存机制
    ├── 减少镜像体积
    ├── 多阶段构建
    └── 安全最佳实践

容器数据管理
├── 数据卷（Volume）
│   ├── 命名卷
│   ├── 匿名卷
│   └── 卷挂载最佳实践
├── 绑定挂载（Bind Mount）
│   ├── 宿主机路径映射
│   └── 权限和隔离
└── tmpfs 挂载
    └── 临时文件系统

容器网络
├── 网络类型
│   ├── bridge（默认）
│   ├── host
│   ├── overlay
│   └── macvlan / ipvlan
├── 端口映射
├── 容器间通信
├── DNS 配置
└── 自定义网络

Docker Compose
├── compose.yaml 编写
├── services 定义
├── volumes 配置
├── networks 配置
├── 依赖关系
├── 环境变量
└── 命令操作
    ├── up / down / ps / logs
    ├── exec / run
    └── build / push
```
**学习资源：**

- 本书入门篇的第 4～6 章（镜像、容器、仓库）和进阶篇的第 7～11 章
- [Docker 官方最佳实践](https://docs.docker.com/build/building/best-practices/)
- [Dockerfile 参考](https://docs.docker.com/reference/dockerfile/)

**时间投入：**

- 理论学习：8～10 小时
- 实操练习：30～40 小时

**项目实战：**
```text
项目 1: Python Web 应用（Flask/Django）
- 编写多阶段 Dockerfile
- 使用 Compose 配置数据库
- 实现热重载开发环境

项目 2: Node.js 微服务
- 优化镜像大小
- 配置 Compose 多个服务
- 设置网络和环境变量

项目 3: 数据库容器化
- PostgreSQL/MySQL 配置
- 数据持久化
- 备份恢复策略
```

#### 第三阶段：生产优化（第 7～12 周）

**学习目标：**

- 掌握容器安全最佳实践
- 理解性能监控和优化
- 学会容器编排（Kubernetes 基础）
- 熟悉 CI/CD 集成

**核心内容：**
```text
容器安全
├── 镜像安全
│   ├── 漏洞扫描（Trivy/Grype/Snyk）
│   ├── 镜像签名和验证（Cosign）
│   ├── SBOM 生成和管理
│   └── 供应链安全
├── 运行时安全
│   ├── 用户和权限
│   ├── Linux 能力机制
│   ├── AppArmor 和 SELinux
│   ├── Rootless 容器
│   └── 安全的 Docker socket 访问
└── 宿主机安全
    ├── API 访问控制
    ├── TLS 认证
    └── 审计日志

性能监控和优化
├── 监控指标体系
│   ├── CPU / 内存 / 网络 / I/O
│   └── 应用级指标
├── 监控工具
│   ├── docker stats
│   ├── cAdvisor
│   ├── Prometheus
│   └── Grafana
├── 性能优化
│   ├── 镜像大小优化
│   ├── 内存和 CPU 限制
│   ├── OOM 诊断和处理
│   └── 网络性能优化
└── 日志管理
    ├── 日志驱动配置
    ├── ELK Stack
    └── 日志聚合

容器编排基础
├── Kubernetes 核心概念
│   ├── Pod / Deployment / Service
│   ├── ConfigMap / Secret
│   └── 健康检查和自动恢复
├── 容器运行时
│   ├── containerd
│   ├── CRI-O
│   └── Docker Engine（通过 cri-dockerd）
├── 网络插件
│   ├── CNI 标准
│   ├── Calico / Flannel / Cilium
│   └── 网络策略
└── 存储和有状态应用
    ├── PV / PVC
    ├── StorageClass
    └── StatefulSet

CI/CD 集成
├── GitHub Actions
│   ├── 镜像构建和推送
│   ├── 安全扫描
│   └── 自动化测试
├── GitLab CI
├── Jenkins Docker 集成
└── Drone

生态工具
├── Buildx（多架构构建）
├── Skopeo（镜像管理）
├── Podman（替代方案）
└── Buildah（镜像构建）
```
**学习资源：**

- 本书第 12～21 章：深入篇和实战篇
- [Kubernetes 官方文档](https://kubernetes.io/docs/)
- [CNCF Trail Map](https://github.com/cncf/trailmap)

**时间投入：**

- 理论学习：15～20 小时
- 实操练习：60～80 小时

**项目实战：**
```text
项目 1: 安全镜像构建流程
- 集成 Trivy 扫描
- 镜像签名和验证
- 生成 SBOM 文档

项目 2: 完整监控栈
- 搭建 Prometheus + Grafana
- 配置告警规则
- 性能数据采集和分析

项目 3: CI/CD 流程
- GitHub Actions 或 GitLab CI 配置
- 自动化镜像构建
- 安全扫描和合规检查
- 自动化部署到 Kubernetes

项目 4: Kubernetes 集群部署
- 本地 K3s 或 kind 集群
- 部署有状态应用
- 配置持久化存储
```

#### 第四阶段：深入进阶（第 13 周以后）

**学习目标：**

- 掌握 Kubernetes 高级特性
- 理解容器运行时的底层实现
- 能够设计和优化大规模容器平台
- 参与开源项目

**核心内容：**
```text
Kubernetes 高级特性
├── 集群管理
│   ├── 节点管理和驱逐
│   ├── 集群自动扩缩容
│   └── 节点亲和性和污点容忍
├── 存储编排
│   ├── 动态存储配置
│   ├── 有状态应用管理（StatefulSet）
│   └── 备份和灾难恢复
├── 服务网格（Service Mesh）
│   ├── Istio / Linkerd / Cilium
│   ├── 流量管理
│   └── 可观测性增强
├── 安全和多租户
│   ├── RBAC（角色访问控制）
│   ├── Network Policy 深入
│   ├── Pod Security Standards（Pod Security Admission）
│   └── 准入控制器（Admission Controller）
└── 性能和扩展性
    ├── 大规模集群优化
    ├── 自定义 Operator
    └── 多集群管理

容器运行时底层
├── Linux 内核机制
│   ├── Namespace 详解
│   ├── Cgroup v1 和 v2
│   ├── OverlayFS 和 UnionFS
│   └── SELinux 和 AppArmor
├── 容器运行时
│   ├── containerd 源码阅读
│   ├── runc 实现
│   ├── gVisor 和 Kata
│   └── Firecracker
└── OCI 标准
    ├── Image Spec
    ├── Runtime Spec
    └── Distribution Spec

DevOps 工程化
├── 大规模集群管理
│   ├── Helm / Kustomize
│   ├── GitOps（Flux / ArgoCD）
│   └── 配置管理
├── 灾难恢复和高可用
│   ├── 多集群部署
│   ├── 故障转移
│   └── 备份策略
├── 成本优化
│   ├── 资源申请和限制
│   ├── 自动扩缩容
│   └── 成本监控
└── 团队协作
    ├── GitFlow 工作流
    ├── 代码审查
    └── 文档编写
```
**可以参与的开源项目：**

- [Kubernetes](https://github.com/kubernetes/kubernetes)
- [Cilium](https://github.com/cilium/cilium)
- [Prometheus](https://github.com/prometheus/prometheus)
- [Docker/Moby](https://github.com/moby/moby)

### 知识点依赖关系

下图从上到下表示建议的学习顺序，同一行并列的主题可以同时学习。

```text
基础概念
├── 容器与虚拟机
├── Docker 三大概念
└── 基础命令
    ↓
Dockerfile 和镜像构建
├── Dockerfile 指令
├── 多阶段构建
└── 镜像优化
    ↓ ↓ ↓
数据管理       网络配置       Docker Compose
├── Volume     ├── Bridge     ├── YAML 编写
├── Bind Mount ├── Overlay    ├── 多容器编排
└── tmpfs      └── 自定义网络 └── 开发工作流
    ↓              ↓              ↓
    └─────────────────────────────┘
          实战项目开发
          ├── Web 应用容器化
          ├── 数据库容器化
          ├── 微服务架构
          └── 本地开发环境
              ↓
容器安全      性能优化      监控和日志
├── 镜像扫描  ├── 大小优化  ├── Prometheus
├── 漏洞管理  ├── 内存优化  ├── Grafana
├── 镜像签名  ├── CPU 优化  └── ELK Stack
└── SBOM      └── 诊断工具
    ↓          ↓          ↓
    └─────────────────────┘
          生产环境
          ├── CI/CD 流程
          ├── 镜像仓库
          ├── 日志集中
          └── 告警系统
              ↓
Kubernetes 基础
├── Pod / Service / Deployment
├── 资源管理
├── 存储管理
└── 网络策略
    ↓
Kubernetes 进阶
├── StatefulSet / DaemonSet
├── Operator 开发
├── 集群管理
└── 服务网格
    ↓
企业级平台设计
├── 多集群管理
├── GitOps 工作流
├── 成本优化
└── 开源贡献
```

### 推荐学习资源

官方文档、发布说明和源码仓库见[附录六：资源链接](resources.md)。

#### 在线课程

- [Docker 官方学习路径](https://docs.docker.com/learn/)：可以在浏览器中完成的入门练习
- [Introduction to Kubernetes（LFS158）](https://training.linuxfoundation.org/training/introduction-to-kubernetes/)：Linux 基金会的 Kubernetes 入门课程
- [Pluralsight](https://www.pluralsight.com/cloud-guru)：提供 Docker、Kubernetes 和云平台课程，已合并 A Cloud Guru 的内容

#### 书籍推荐

- 《深入浅出 Docker》：Nigel Poulton 著，*Docker Deep Dive* 的中译本
- 《Kubernetes 权威指南》：系统介绍 Kubernetes 的原理与使用
- 《SRE：Google 运维解密》：介绍大规模生产系统的运维方法

#### 博客

- [Docker 官方博客](https://www.docker.com/blog/)
- [Kubernetes 官方博客](https://kubernetes.io/blog/)
- [CNCF 博客](https://www.cncf.io/blog/)

### 认证指南

以下费用和考试安排可能调整，报名前请以官网为准。

#### Docker 认证

Docker Certified Associate（DCA）由 Mirantis 负责，考试信息见[官方页面](https://training.mirantis.com/certification/dca-certification-exam/)：

- 题目：55 道，包括 13 道选择题和 42 道逐项判断选择题（DOMC）
- 时间：90 分钟
- 费用：199 美元
- 有效期：2 年
- 及格分数：官方未公布

各领域所占比例如下：

| 领域 | 比例 |
|------|------|
| 编排 | 25% |
| 镜像创建、管理和 Registry | 20% |
| 安装与配置 | 15% |
| 网络 | 15% |
| 安全 | 15% |
| 存储与卷 | 10% |

其中“编排”主要考查 Swarm，也涉及 Kubernetes 的基本概念。考试还包括 Mirantis 企业版产品的内容，本书没有涉及，需要另外学习官方大纲列出的资料。

准备建议：

1. 学习本书第 1～11 章，掌握镜像、容器、网络、存储和 Compose 的用法；
2. 按照官方大纲，在多节点环境中练习 Swarm 的服务、网络、密钥和节点管理；
3. 熟练使用 `docker build`、`docker run`、`docker inspect`、`docker service`、`docker stack`、`docker network` 和 `docker volume` 等命令。

#### Kubernetes 认证

Kubernetes 的三项认证由 CNCF 和 Linux 基金会提供，均为 2 小时的在线实操考试，费用 445 美元，有效期 2 年。考试大纲见 [cncf/curriculum](https://github.com/cncf/curriculum)。

| 认证 | 主要内容 | 及格分数 |
|------|----------|----------|
| [CKA](https://training.linuxfoundation.org/certification/certified-kubernetes-administrator-cka/)（管理员） | 集群安装、管理和故障排查 | 66% |
| [CKAD](https://training.linuxfoundation.org/certification/certified-kubernetes-application-developer-ckad/)（应用开发者） | 应用的设计、部署和维护 | 66% |
| [CKS](https://training.linuxfoundation.org/certification/certified-kubernetes-security-specialist/)（安全专家） | 集群和工作负载安全，报考前必须通过 CKA | 67% |

### 常见面试题与答案要点

#### 基础概念面试题

**Q1: Docker 容器和虚拟机有什么区别？**

要点：

```text
虚拟机：
- 通过硬件虚拟化运行，拥有独立的内核和完整的操作系统
- 启动时间：通常为几十秒到几分钟
- 额外内存占用：通常为数百 MB 到数 GB
- 有虚拟化开销，大小取决于负载

容器：
- 是宿主机上的进程，与宿主机共享内核
- 启动时间：通常为几秒或更短
- 额外内存占用：通常为 MB 级
- 性能接近原生

取舍：容器启动快、密度高；虚拟机隔离更强，
可以运行与宿主机不同的内核
```
**Q2: 什么是 Docker 镜像？它是如何存储的？**

要点：

```text
镜像的组成：
- 一组只读的文件系统层，每层记录相对前一层的变化
- 一份配置，包括默认命令、环境变量和目标平台等

存储方式：
- RUN、COPY、ADD 指令创建新的文件系统层
- 各层按内容摘要标识，多个镜像可以共用相同的层
- 启动容器时，在只读层之上增加一个可写层；
  可写层属于容器，不属于镜像

优点：
- 共用基础层，减少存储和传输
- 层缓存可以加快构建
```
**Q3: 容器如何实现隔离？**

要点：

```text
1. Namespace（隔离可见的资源）：
   - PID：进程
   - Network：网络接口、路由和端口
   - Mount：挂载点
   - UTS：主机名
   - IPC：进程间通信
   - User：用户和用户组（Docker 默认不启用）
   - Cgroup：cgroup 目录视图

2. Cgroup（限制资源用量）：
   - CPU、内存、磁盘 I/O 和进程数

3. Linux 能力机制：
   - 默认只保留部分 root 权限

4. seccomp：
   - 默认禁止一部分系统调用

5. SELinux / AppArmor（强制访问控制）
```

#### Dockerfile 面试题

**Q4: 如何优化 Docker 镜像大小？**

要点：

```text
1. 选择合适的基础镜像，体积从小到大依次为：
   scratch < alpine:3.24 < python:3.14-slim < python:3.14

2. 多阶段构建：
   - 编译工具只留在构建阶段
   - 最终阶段只包含运行所需的文件
   - 适用于 Go、Java、Node.js 等项目

3. 在同一条 RUN 指令中清理包管理器缓存：
   apt-get install ... && rm -rf /var/lib/apt/lists/*
   dnf install ... && dnf clean all
   apk add --no-cache ...
   pip install --no-cache-dir ...

4. 不安装推荐但非必需的包：
   apt-get install --no-install-recommends

5. 使用 .dockerignore：
   避免 COPY . . 把无关文件复制到镜像中

6. 去除调试符号：
   Go: -ldflags="-w -s"
   C/C++: strip binary
```
**Q5: CMD 和 ENTRYPOINT 有什么区别？**

要点：

```text
CMD：
- 定义容器默认命令
- 容器运行时可被覆盖：docker run image_name custom_cmd
- Dockerfile 中有多个 CMD 时，只有最后一个生效

ENTRYPOINT：
- 定义容器运行的程序
- docker run 中镜像名后面的参数会追加到它之后
- 需要替换时使用 docker run --entrypoint
- CMD 可以为它提供默认参数

推荐用法：
ENTRYPOINT ["python", "app.py"]
CMD ["--port", "8000"]

# 运行 docker run image --debug 会执行：
# python app.py --debug
```

#### 网络和存储面试题

**Q6: Docker 网络驱动的区别？**

要点：

```text
bridge（默认）：
- 容器连接到宿主机上的虚拟网桥
- 通过端口映射对外提供服务
- 自定义 bridge 网络支持用容器名互相访问

host：
- 容器直接使用宿主机的网络栈
- 没有网络隔离，也不需要端口映射，-p 选项不生效

overlay：
- 基于 VXLAN 实现跨主机通信，用于 Swarm
- 默认使用 UDP 4789 端口传输数据
- 有封装开销
- Kubernetes 通常由 CNI 插件实现跨主机网络

macvlan / ipvlan：
- 容器直接使用物理网络中的 IP 地址
- macvlan 为每个容器分配独立的 MAC 地址，
  ipvlan 的容器共用父接口的 MAC 地址
- 用于与物理网络集成

none：
- 只有回环接口，不能访问外部网络
```
**Q7: Volume 和 Bind Mount 有什么区别？**

要点：

```text
Volume：
- 由 Docker 创建和管理
- 在 Linux 上默认位于 /var/lib/docker/volumes/
- 不依赖宿主机的目录结构
- 可以通过卷驱动使用远程存储
- 适合保存数据库等需要持久化的数据

Bind Mount：
- 挂载宿主机上的指定目录或文件
- 依赖宿主机的目录结构和文件权限
- 容器可以修改宿主机上的文件
- 适合在开发时挂载源代码、在部署时挂载配置文件

tmpfs：
- 数据只保存在内存中，容器停止后丢失
- 适合临时文件和不应写入磁盘的敏感数据
```

#### 安全和生产面试题

**Q8: 如何提高 Docker 安全性？**

要点：

```text
镜像安全：
- 使用官方镜像或可信镜像源
- 定期扫描漏洞（Trivy/Grype）
- 镜像签名验证（Cosign）
- 生成和管理 SBOM

容器运行：
- 以非 root 用户运行
- 使用只读根文件系统（--read-only）
- 移除不需要的 Linux 能力（--cap-drop）
- 限制内存、CPU 和进程数
- 启用 seccomp，以及 AppArmor 或 SELinux

宿主机安全：
- 远程访问 API 时使用 SSH 或双向 TLS 认证
- 不把 /var/run/docker.sock 挂载到容器中
- 使用 rootless 模式
- 定期更新 Docker

网络安全：
- 用自定义网络隔离不同的应用
- 只发布必要的端口，内部服务绑定到 127.0.0.1
```
**Q9: 容器被 OOM 杀死，如何诊断和解决？**

要点：

```text
诊断：
1. 检查容器是否发生过内存不足：
   docker inspect --format '{{.State.OOMKilled}}' <container>

2. 查看宿主机内核日志：
   sudo dmesg -T | grep -i 'out of memory'

3. 监控内存使用：
   docker stats <container>
   docker top <container> -eo pid,rss,args

解决：
1. 检查应用是否存在内存泄漏：
   使用内存分析工具（如 Java 的 heap dump、Go 的 pprof）

2. 让运行时的堆上限低于容器的内存限制：
   Java: -XX:MaxRAMPercentage
   Node.js: --max-old-space-size

3. 确认用量合理后，增加内存限制：
   docker update -m 2g --memory-swap 2g <container>
   （已有的 swap 上限小于新的内存限制时，
   只修改 -m 会报错）
```
**Q10: 如何在 CI/CD 中集成 Docker？**

要点：

```text
构建和测试：
- 由 push 或合并请求触发
- 运行单元测试
- 用 docker build 构建镜像，以 Git 提交哈希和版本号作为标签
- 用 Trivy 等工具扫描漏洞

发布：
- 将镜像推送到 Registry，记录镜像摘要
- 生成并保存 SBOM 和构建来源证明
- 用 Cosign 对镜像摘要签名

部署：
- 验证镜像签名
- 在部署配置中引用镜像摘要
- 由 Argo CD、Flux 等工具同步到集群

监控：
- 收集日志和指标，异常时告警
- 出现问题时回滚到上一个镜像摘要
```

### 学习进度跟踪模板

```markdown
# Docker 学习进度跟踪

## 第一阶段：基础入门
- [ ] 学完第 1～3 章
- [ ] 完成基础命令练习
- [ ] 创建第一个镜像并推送到 Docker Hub

## 第二阶段：核心开发
- [ ] 学完第 4～11 章
- [ ] 用多阶段构建将一个 Web 应用容器化
- [ ] 用 Compose 部署包含数据库的多容器应用
- [ ] 完成一次数据卷的备份和恢复

## 第三阶段：生产优化
- [ ] 学完第 12～21 章
- [ ] 为镜像增加漏洞扫描和签名
- [ ] 搭建监控和日志系统
- [ ] 配置 CI/CD 流程
- [ ] 在本地 Kubernetes 集群中部署应用

## 第四阶段：深入进阶
- [ ] 学习 Kubernetes 高级特性和服务网格
- [ ] 研究容器运行时的底层实现
- [ ] 参与开源项目

## 证书目标（可选）
- [ ] DCA
- [ ] CKA
- [ ] CKAD
```

### 快速参考速查表

下面列出最常用的命令，完整列表见[附录三](command/docker.md)。

```bash
# 镜像管理
docker build -t image:tag .               # 构建镜像
docker images                             # 列出镜像
docker rmi image:tag                      # 删除镜像
docker tag source:tag target:tag          # 为镜像添加标签
docker push registry/image:tag            # 推送镜像
docker pull image:tag                     # 拉取镜像
docker history image:tag                  # 查看镜像历史
docker inspect image:tag                  # 查看镜像详情

# 容器管理
docker run [OPTIONS] image                # 创建并启动容器
docker ps [-a]                            # 列出运行中的（全部）容器
docker stop/start/restart container       # 停止、启动或重启容器
docker rm container                       # 删除已停止的容器
docker logs [-f] container                # 查看日志
docker exec -it container cmd             # 在运行中的容器内执行命令
docker inspect container                  # 查看容器详情
docker stats [container]                  # 查看资源使用

# 网络管理
docker network ls                         # 列出网络
docker network create name                # 创建网络
docker network connect name container     # 将容器连接到网络
docker network inspect name               # 查看网络详情

# 卷管理
docker volume ls                          # 列出卷
docker volume create name                 # 创建卷
docker volume rm name                     # 删除卷
docker volume inspect name                # 查看卷详情

# Docker Compose
docker compose up [-d]                    # 创建并启动服务
docker compose down                       # 停止并删除容器和网络
docker compose ps                         # 列出服务的容器
docker compose logs [-f] [service]        # 查看日志
docker compose exec service cmd           # 在服务的容器中执行命令
docker compose build                      # 构建服务镜像
```
