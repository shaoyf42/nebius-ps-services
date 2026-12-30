> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/VERSIONS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="version-qualification"></a>

# 版本验证

<a name="completed-prepared-environment-runs"></a>

## 已完成的预备环境运行

在准备好的 NVIDIA H200 集群上，全部 14 项实践实验完成了 `small` 与 `large` 两种配置（28 个已验证导出）。关于证据范围与限制，请参阅 [实验结果](../../gpu-optimizations/reference/lab-results) 和 [目录验证记录](../../docs/profiling-validation.md)。

记录的框架是 PyTorch `2.14.0+cu130`，CUDA 运行时为 `13.0`。

观测到的性能分析器 CLI/查看器配对为 Nsight Systems `2026.4.1` 和 Nsight Compute `2026.2.1`；调度器报告 Slurm `25.11.3`。这些运行验证了记录的实验在各自预备环境中的情况；并不证明全新安装、每项可选扩展或 H100 上的性能。

<a name="h100-target-and-installation-candidates"></a>

## H100 目标与安装候选

以下目标及待完成检查描述 H100 教学环境。与上述已完成 H200 证据保持分离。

| 组件 | 课程目标 | 证据状态 |
| --- | --- | --- |
| Python | 3.12 | 本地已安装；集群一致性待确认 |
| PyTorch | 2.14.0 清单为权威 | 全新 Linux/H100 安装与验证待完成；未批准回退 |
| Nsight Systems 和 Compute | 与站点兼容的当前工具 | 实际性能分析器启用待完成 |
| GPU | 一块完整非 MIG H100；分布式实验使用独立高级课程 | 实际验证待完成 |

精确的性能分析器和框架版本应记录到每项基准测试中，因为追踪模式、内核分派及编译器行为可能变化。

<a name="networking-workshop-qualification"></a>

## 网络研讨实验验证

NCCL Tests v2.20.0，源码提交
`b4d5beebca8a76cf01335f724d154b9b9d394d96`，是已审查的外部基准测试候选。其支持 MPI 的构建、各节点精确二进制哈希及加载的 CUDA/NCCL/MPI 库仍需要 Linux/H100 验证。本课程不安装它，也不改变 PyTorch 环境。当前官方 NCCL 文档描述 2.31.2；这是研究背景，而不是运行时固定版本。
将 `torch.cuda.nccl.version()` 与外部基准测试的 nccl_headers 和 nccl_library 记录分开记录。

高级实验 10 接受 v2.20.0 float/sum 标准表，在一个八 H100 节点上使用八个 rank，或跨两个八 H100 节点使用十六个 rank。站点提供经过验证的 MPI/Slurm 集成。可选逐迭代及调优报告列属于单独诊断，不被稳定解析器接受。RoCE/GDR/QP 试验需要经过验证的互连和注册路径；它们不是隐含的核心平台特性。

<a name="transfer-pipeline-qualification"></a>

## 传输流水线验证

实验 19 和 20 使用现有 PyTorch 候选环境。其源码契约遵循文档化传输与性能分析 API，但 CUDA 流顺序、缓冲区生命周期及重叠仍需 H100 验证。CPU 控制测试检查循环逻辑；它们不能证实并发设备执行。

<a name="shared-profiling-qualification"></a>

## 共享性能分析验证

使用 [实验指南](../lab-guide.md#lab-preparation) 进行准备，并采用集群管理的性能分析路线。每次运行记录匹配的 CLI/查看器标识。安装不能证明驱动、任一工作节点、所选原生运行时或可选容器、硬件计数器访问已完成验证；这些主张需要相关探针测试与报告检查。保留上述现有 AI 运行时标识；更换性能分析器不意味着获准改变这些环境或添加采集器及指标数据库。

准备好的 H200 运行时及适用的实际性能分析捕获记录见上文。本轮工作未重新运行完整基础设施安装程序，也未验证 H100 目标。

<a name="advanced-fabric-qualification"></a>

## 高级互连验证

文档所述基础目标使用两个单 H100 工作节点；所有分布式 GPU 实验现在属于独立的双八 H100 路线。八/十六 rank 启动器需要禁用 MIG 的完整设备、NVLink 对等路径及活跃 InfiniBand。物理拓扑检查不能替代 Fabric Manager 健康、MPI/NCCL 兼容性或 GPUDirect 注册验证。这些源码变更不声称已经完成实际 16-H100 验证。

高级课程负责这些互连实验及选定的原生工具依赖。使用实验指南完成准备，保留组件构建凭据，并在接受比较之前验证两个节点上相同的运行时。

