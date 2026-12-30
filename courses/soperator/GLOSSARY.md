> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/soperator/GLOSSARY.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="glossary"></a>

# 术语表

- **Account（账户）**：Slurm 中用于记录资源用量和应用调度策略的关联关系，不等同于 Linux 用户组。
- **Allocation（资源分配）**：在限定时间内授予作业的资源。
- **Controller（控制器）**：Slurm 调度服务 `slurmctld`。
- **Custom resource（自定义资源）**：表示应用专用对象的 Kubernetes API 扩展；控制器可以调节相应对象和运行资源，使实际状态符合声明。
- **DCGM**：NVIDIA Data Center GPU Manager，提供 GPU 健康状态和遥测功能。
- **Jail**：Soperator 的共享 Linux 用户文件系统，排除一些特殊或节点本地路径。
- **Job（作业）**：已调度的工作请求及其资源分配。
- **Job step（作业步骤）**：资源分配中的一次执行，通常由 `srun` 启动。
- **Kubernetes node（节点）**：Kubernetes 运行 Pod 的工作机器，可以是物理机或虚拟机。
- **Login node（登录节点）**：用户准备、提交工作及读取结果的入口。
- **MUNGE**：在可信 Slurm 组件之间认证消息的凭据服务。
- **NodeSet**：描述一组工作 Pod 的 Soperator 自定义资源。
- **Operator**：调节声明和观察到的应用资源，使两者一致的 Kubernetes 控制器。
- **Partition（分区）**：命名的 Slurm 工作节点和调度规则集合，并非私有资源分配。
- **Pod**：Kubernetes 中被共同放置到一个主机上的容器组合单位。
- **Rank / world size**：分布式应用的进程索引/进程总数。
- **REST API**：通过可选的 `slurmrestd` 以 HTTP 提供的程序化 Slurm 访问接口。
- **RSS**：驻留集大小（Resident Set Size）；进程在主机 RAM 中驻留的内存，不是 GPU 显存。
- **Slurm CPU**：可被调度的 CPU 资源，根据站点配置可能表示核心或线程。
- **SlurmCluster / SlurmNodes**：集群自定义资源/其服务角色配置类型。
- **StatefulSet**：维护具有稳定身份的 Pod 的 Kubernetes 工作负载资源。
- **Task（任务）**：Slurm 启动的进程，该进程也可能启动子进程。
- **Worker（工作节点）**：运行 `slurmd` 和分配到的应用工作的 Slurm 计算环境。

