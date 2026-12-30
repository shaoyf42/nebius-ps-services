> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/VERSIONS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="versions-and-environment"></a>

# 版本与环境

<a name="completed-prepared-environment-runs"></a>

## 已完成的预配置环境运行

全部 34 个实践实验均已在预配置的 NVIDIA H200 集群上完成 `small` 和 `large` 两种配置（68 份已验证的导出结果）。证据范围与局限请参见[实验结果](../../advanced-gpu-communication/reference/lab-results)以及[目录验证记录](../../docs/profiling-validation.md)。

记录的框架环境包括 PyTorch `2.14.0+cu130` 与 CUDA `13.0`、PyTorch `2.13.0a0+8145d630e8.nv26.06` 与 CUDA `13.3`。厂商引擎保留各自独立的预配置环境。分配的 GPU 数并不能确定活跃 rank 的数量；请使用各实验的启动及结果记录。

观察到的性能分析器 CLI/查看器版本组合为 Nsight Systems `2026.4.1` 与 Nsight Compute `2026.2.1`；调度器报告的版本为 Slurm `25.11.3`。这些运行验证了预配置环境下所记录的实验。它们不能证明从零安装、所有可选扩展或 H100 上的性能。

<a name="h100-target-and-installation-candidates"></a>

## H100 目标与候选安装方案

下列目标及待检查项描述 H100 教学环境。将其与上述已完成的 H200 证据分开。

| 环境 | 待验证候选方案 | 身份和边界 |
| --- | --- | --- |
| 课程 PyTorch | requirements.txt | 机制实验使用独立共享虚拟环境；记录解析后的软件包。 |
| Nsight Systems / Compute | 集群管理的 CLI/查看器组合 | 记录匹配的工具与查看器版本，并验证两台工作节点的计数器权限；已完成实验的版本见上文。 |
| NIXLBench |v1.4.1 | Commit 778edd1d1a50936b12c264879e12ef465e629002；UCX 1.22.0 与 Dynamo 隔离。 |
| Megatron Bridge |tag v0.6.0 | Commit 51885cf132b2814188b6855c25a8588254274c2a；该标签声明的软件包版本为 0.6.1 加源码后缀。已为选定实验准备 Python 3.12 和隔离的固定版本 Bridge 运行时；ABI 和执行仍待验证。 |
| Dynamo |1.4.2 | 源码 2ecbdfdf192c69c02c6d21e931d20d3b4a0bb64a；vLLM 0.26.0、Torch 2.11 / CUDA 13。来自 de8115ca97d3f8fb63a4988e9b4d4a038b2e0f72、针对已准备运行时 UCX/RDMA 协议栈联合构建的 NIXL/NIXL-EP 1.3.2 cu13；SM90。 |
| AIPerf |0.12.0 | 源码 `be53bf2953d30e46c500e6a80fc1f8b6f84bc718`；独立环境，已检查输出模式（schema）。 |
| 服务模型 |Qwen/Qwen3-8B BF16 | 修订版本 `b968826d9c46dd6066d109eabc6255188de91218`；固定分词器与权重。 |

按照[实验指南](../lab-guide.md#lab-preparation)，通过单条命令准备所有可用实验软件，包括互连工具、NCCL Tests、模型依赖与可选容器练习。精确固定源码版本可减少漂移，但不能证明原生依赖及 GPU/网络运行时能够协同工作。验证后，私下保留解析后的依赖清单、实际软件包版本、驱动、CUDA、NCCL、UCX、拓扑和二进制文件哈希。对于交付的运行时，保留解析后的原生软件包清单；对于预配置容器类型，保留不可变镜像摘要。

Bridge 的标签名称不是其发行包版本。应以固定版本的源码和可编辑的 Megatron-Core 子模块为准。其针对稠密工作负载的精简依赖组合需要在每个新目标环境中验证；不要断言普通空白 Python 环境等同于 NVIDIA 预配置的训练软件栈。

使用实测比较结果之前，验证 16 GPU 拓扑及厂商冒烟测试。Systems 捕获会增加开销。Compute 重放仅限独立的本地内核，而非正在运行的分布式集合通信。两台各配备单 GPU 且使用 TCP 的工作节点无法验证此平台的 NVLink/NVSwitch 或 InfiniBand 行为。

