> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/VERSIONS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="version-qualification"></a>

# 版本资格验证

<a name="completed-prepared-environment-runs"></a>

## 已完成的预准备环境运行

所有 16 项实践实验在预准备的 NVIDIA H200 集群上完成 `small` 和 `large` 两种预设（32 份经验证的导出结果）。关于证据范围和局限，参见 [实验结果](../../llm-training/reference/lab-results) 和 [目录验证记录](../../docs/profiling-validation.md)。

记录的框架为 PyTorch `2.14.0+cu130`，CUDA 运行时为 `13.0`。实验 22 在独立准备的兼容环境中使用 Transformer Engine `2.19.0`。

观测到的性能分析器 CLI/查看器对应版本为 Nsight Systems `2026.4.1` 和 Nsight Compute `2026.2.1`；调度器报告 Slurm `25.11.3`。这些运行验证了所记录实验在各自预准备环境中的能力，不能证明从零安装、每项可选扩展或 H100 上的性能。

<a name="h100-target-and-installation-candidates"></a>

## H100 目标及安装候选项

以下目标和待完成检查描述 H100 教学环境。应与上面已完成的 H200 证据区分开。

入门实验 32 使用已有 PyTorch 2.13.0 环境在本地 CPU 上执行。这仅是算法冒烟测试证据：它既不验证全新的目标环境，也不授权依赖回退，亦不能证明 CUDA/H100 行为。该实验无需额外依赖。

| 组件 | 课程目标 | 证据状态 |
| --- | --- | --- |
| Python | 3.12 | 本地环境存在；待验证集群一致性 |
| PyTorch | 以 2.14.0 清单为准 | 待全新 Linux/H100 安装及资格验证；未批准回退 |
| Transformers、PEFT、TRL、datasets、accelerate | `requirements.txt` 中的精确候选固定版本 | 待目标环境全新安装和联合兼容性验证 |
| Transformer Engine | 2.19.0，实验 22 隔离使用 `te.autocast` | H100 ABI 和运行时待验证 |
| GPU 和 Slurm | 一块完整 H100；分布式资格验证属于高级实验 | 待实际运行验证 |

一起安装 `requirements.txt` 中的固定版本。Transformers 5.25 需要 Hugging Face Hub 2.x 系列中的 2.4 或更高版本。Datasets 5.2 支持此范围，而 Datasets 5.0.1 要求 Hub 低于 2.0。使用 5.25.1 补丁版本，因为 TRL 1.20 排除了 Transformers 5.25.0。

不要使用已弃用的 `fp8_autocast` 示例。随 FP8 结果记录实际 Transformer Engine 配方、预热、PyTorch ABI 和内核。

<a name="ddp-bucket-and-hook-qualification"></a>

## DDP 梯度桶和 hook 验证

[高级实验 21](../advanced-gpu-communication/reference/labs/21_ddp_buckets.md) 使用已准备好的 PyTorch 环境及站点验证过的 NCCL 栈。Hook 支持、实际梯度桶行为及数值轨迹需要双节点 H100 资格验证。Nsight 启动器需要两个节点上均有兼容的性能分析器。CPU 参考及启动器测试不能证明这些实际运行行为或训练收敛。

<a name="shared-profiling-qualification"></a>

## 通用性能分析资格验证

通过 [实验指南](../lab-guide.md#lab-preparation) 进行准备并采用集群管理的性能分析路线。随每次运行记录匹配的 CLI/查看器标识。安装不能验证驱动程序、任何一个 worker、选定的原生运行时或可选容器以及硬件计数器访问；这些判断需要相应的预检测试和报告检查。保持上述现有 AI 运行时标识不变；改变性能分析器并不授权修改这些环境或增加采集器和指标数据库。

预准备的 H200 运行时和适用的实际性能分析器捕获在上方记录。本次测试未重新运行完整的基础设施安装程序，也未验证 H100 目标。

<a name="advanced-fabric-qualification"></a>

## 高级高速互连资格验证

记录的基础目标使用两个各有一块 H100 的 worker；所有分布式 GPU 实验现在属于独立的双节点、各八块 H100 的路线。八/16 rank 启动器要求完整设备、禁用 MIG、具有 NVLink 点对点路径及活跃的 InfiniBand。物理拓扑检查不能替代 Fabric Manager 健康状态、MPI/NCCL 兼容性或 GPUDirect 注册资格验证。这些源码变更不声称已完成实际 16-H100 资格验证。

高级课程负责这些高速互连实验及其选定的原生工具依赖。用实验指南进行准备，保留组件构建凭据，并在接受比较结果之前验证两个节点上的同一个运行时。

