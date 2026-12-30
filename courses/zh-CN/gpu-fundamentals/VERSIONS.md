> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/VERSIONS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="version-qualification"></a>

# 版本验证

<a name="completed-prepared-environment-runs"></a>

## 已完成的预备环境运行

全部 11 个实践实验均在已准备的 NVIDIA H200 集群上完成了 `small` 和 `large` 配置（22 个经过验证的导出结果）。有关证据范围和限制，请参阅[实验结果](../../gpu-fundamentals/reference/lab-results)与[目录验证记录](../../docs/profiling-validation.md)。

记录的框架是 PyTorch `2.14.0+cu130`，CUDA 运行时为 `13.0`。

观察到的分析工具 CLI/查看器配对是 Nsight Systems `2026.4.1` 和 Nsight Compute `2026.2.1`；调度器报告 Slurm `25.11.3`。这些运行验证了所记录的实验在其预备环境中的有效性，但不证明全新安装、每种可选扩展或在 H100 上的性能。

<a name="h100-target-and-installation-candidates"></a>

## H100 目标和安装候选

下列目标及待检查项描述 H100 教学环境。请将其与上面已完成的 H200 证据分开。

| 组件 | 课程目标 | 证据状态 |
| --- | --- | --- |
| Python | 3.12 | 本地已安装；待验证目标集群一致性 |
| PyTorch | 2.14.0，以清单为准 | 待全新 Linux/H100 安装及验证；未批准回退版本 |
| CUDA 运行时 | PyTorch 验证的 H100 运行时 | 待激活目标环境 |
| GPU | 一张完整的非 MIG NVIDIA H100，计算能力 9.0 | 待现场验证 |
| Slurm | 站点支持的版本 | 待现场验证 |

不要仅凭工具包版本推断驱动兼容性。记录结果对应的实际框架运行时、驱动、GPU 和执行的内核路径。

<a name="shared-profiling-qualification"></a>

## 共享性能分析资格验证

使用[实验指南](../lab-guide.md#lab-preparation)完成准备和集群管理的性能分析流程。在每次运行中记录匹配的 CLI/查看器标识。安装并不能验证驱动、任一工作节点、选定的原生运行时或可选容器，以及硬件计数器访问；这些陈述需要相关探针测试和报告检查。保留上述已有 AI 运行时标识；更改分析工具并不授权更改这些环境或添加采集器和指标数据库。

上面记录了预备 H200 运行时及适用的现场性能分析捕获。本轮未重新运行完整的基础设施安装器，也未验证 H100 目标。

<a name="advanced-fabric-qualification"></a>

## 高级互联结构验证

已有文档的基本目标使用两个单 H100 工作节点；所有分布式 GPU 实验现在属于独立的双节点各八张 H100 路线。八/十六 rank 启动器需要关闭 MIG 的完整设备、NVLink 对等路径及活动 InfiniBand。物理拓扑检查不能替代 Fabric Manager 健康、MPI/NCCL 兼容性或 GPUDirect 注册验证。这些源代码改动没有声称完成十六张 H100 的现场验证。

高级课程负责这些互联实验及选定的原生工具依赖。使用实验指南完成准备，保留组件构建凭据，并在接受比较前验证两个节点上的同一运行时。

