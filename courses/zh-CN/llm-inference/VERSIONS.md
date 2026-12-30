> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/VERSIONS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="version-qualification"></a>

# 版本验证

<a name="completed-prepared-environment-runs"></a>

## 已完成的预备环境运行

所有 22 项实践实验均在准备好的 NVIDIA H200 集群上完成了 `small` 和 `large` 配置（44 项经验证的导出结果）。参见[实验结果](../../llm-inference/reference/lab-results)及[目录验证记录](../../docs/profiling-validation.md)，了解证据范围与限制。

记录的机制实验运行包括 PyTorch `2.14.0+cu130` 和 `2.13.0+cu130`，二者的 CUDA 运行时均为 `13.0`。服务配置使用各自准备的环境；导出文件中为空的软件字段不能证明特定引擎或框架版本。仅 CPU 的课程仍然只提供 CPU 证据。

观测到的性能剖析器 CLI/查看器版本组合为 Nsight Systems `2026.4.1` 和 Nsight Compute `2026.2.1`；调度器报告 Slurm `25.11.3`。这些运行验证了记录的实验在其准备好的环境中可行，但不能证明全新安装、每种可选扩展或 H100 上的性能。

<a name="h100-target-and-installation-candidates"></a>

## H100 目标及候选安装版本

下列目标及待完成检查描述 H100 教学环境，需与上述已完成的 H200 证据分开。

入门实验 35 在现有 PyTorch 2.13.0 环境中使用 CPU 本地执行。这仅是算法冒烟验证证据：不会验证独立的机制/服务环境、批准依赖项回退或证明 CUDA/H100 行为。它不下载任何模型或引擎。

| 组件 | 课程目标 | 证据状态 |
| --- | --- | --- |
| Python | 3.12 | 本地服务环境存在；等待集群一致性验证 |
| PyTorch | 2.14.0，以机制实验清单为准 | 等待全新 Linux/H100 安装与验证；未批准回退 |
| Transformers | 固定的机制实验候选集合 | 等待目标环境安装与联合兼容性验证 |
| 原生 vLLM | 0.28.0 | 等待 Linux/H100 安装与引擎激活 |
| TensorRT-LLM 和 Triton | 用于可选练习的固定容器；包含在默认准备中 | 安装与目标环境验证相互独立 |
| 原生 AIPerf | 0.12.0 | 等待目标环境验证 |
| Dynamo 容器预检 | 用于可选练习的固定容器；包含在默认准备中 | 等待传输/拓扑验证，暂缓 |

对于可选容器，不要替换成未经验证的“latest”镜像。验证后，记录完整且不可变的摘要、模型修订版本、驱动、运行时及启动参数。

<a name="kv-retention-policy-qualification"></a>

## KV 保留策略验证

实验 36 只使用 Python 标准库代码和课程结果辅助工具。其容量、传输速率及 Prefill 成本均是明确声明的建模输入，而非测量值。运行模型不会验证 CUDA、服务引擎、持久化 KV 恢复或 GPUDirect Storage 路径。

<a name="shared-profiling-qualification"></a>

## 通用性能剖析验证

使用[实验指南](../lab-guide.md#lab-preparation)了解准备流程及集群管理的性能剖析路径。每次运行都记录匹配的 CLI/查看器身份。安装并不能验证驱动、任一工作节点、所选原生运行时或可选容器、硬件计数器访问权限；这些结论需要相关探测测试及报告检查。保留上述现有 AI 运行时身份；更改性能剖析器并不意味着批准修改那些环境或添加收集器和指标数据库。

上文记录了准备好的 H200 运行时及适用的实时性能捕获。本次测试活动未重新运行完整基础设施安装程序，也未验证 H100 目标环境。

<a name="advanced-fabric-qualification"></a>

## 高级互连验证

文档中的基础目标使用两个各有 1 张 H100 的工作节点；现在所有分布式 GPU 实验均属于独立的双节点（每节点 8 张 H100）路线。8/16 rank 启动器需要禁用 MIG 的完整设备、NVLink 对等路径和活跃的 InfiniBand。物理拓扑检查不能替代 Fabric Manager 健康检查、MPI/NCCL 兼容性或 GPUDirect 注册验证。这些源码改动不声称已经完成真实的 16 张 H100 验证。

高级课程负责这些互连实验及其选定的原生工具依赖。使用实验指南进行准备，保留组件构建回执，在接受比较之前验证两个节点使用相同运行时。

