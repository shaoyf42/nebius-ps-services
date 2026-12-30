> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/README.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="custom-cuda-kernels-for-gpu-optimization"></a>

# 面向 GPU 性能优化的自定义 CUDA 内核

[阅读课程](COURSE.md) · 预计指导学习时间：**36 小时**。

学习何时有理由编写自定义内核，再构建内核并依据库参考实现进行验证。先完成 GPU 基础与 GPU 性能优化课程。阅读 [GPU 性能工具](../gpu-performance-tools/COURSE.md) 学习性能分析，需要复习张量时阅读 [面向 GPU 性能工程的 PyTorch](../pytorch-gpu-performance-engineering/COURSE.md)。本课程学习者编写的代码为 CUDA C++20。

<a name="learning-route"></a>

## 学习路线

从库优先的决策、可复现的 SM90 构建以及一个正确的向量内核入手。在流水线与 RMSNorm 中组合多种机制之前，学习验证、内存、归约和资源限制。

- 完成第 4 课后，演示一个边缘情况、解释 memcheck 的覆盖范围，以及选择一个性能分析问题。共享内存工作中重新使用 racecheck/synccheck。
- 完成第 10 课后，区分资源受限和工作量不均。
- 第 14 课完成必需的单 GPU 路径。第 15–16 课可选。实验 10 的 Hopper 线程块集群在一张 GPU 内运行；跨 GPU 工作属于 [进阶实验](../advanced-gpu-communication/COURSE.md)。

<a name="before-the-first-lab"></a>

## 首次实验前

使用一张完整 H100 及 [实验指南](../lab-guide.md#lab-preparation) 与 [版本和环境](VERSIONS.md) 中批准的 CUDA 运行时。准备过程无需 GPU 即可编译 SM90 二进制和实验 10 单独的 SM90a 目标；这些构建尚未经过 GPU 验证。在运行其他内核实验前，先在已分配 GPU 的环境中运行 [实验 13](reference/labs/13_h100_preflight.md)：

```bash
sbatch slurm/13_h100_preflight.sbatch --workload small
```

受支持的 H200 替代设备仅能形成针对该观测设备而非 H100 性能的证据。综合实验各次试验使用同一 GPU。实验 09 的融合偏置/ReLU 参考需要 CUTLASS；禁用它不能构成验收证据。实验指南中描述了可选的容器构建与测试练习。

<a name="completion"></a>

## 完成

保留独立参考检查、相关 Sanitizer 结果、有针对性的性能分析器证据和重复的未插桩试验。针对要调查的故障选择 memcheck、racecheck、initcheck 或 synccheck；Sanitizer 耗时包含诊断开销。分布式 CUDA/NCCL 不在本课程范围内。

核心路线完成后的可选阅读参见 [下一步去哪里](NEXT-STEPS.md)。

<a name="reference-guides"></a>

## 参考指南

- [版本和环境](VERSIONS.md)：运行时标识与验证范围。
- [就绪检查](reference/cluster-smoke-test.md)：解释结果之前的检查。
- [实验机制与证据](reference/lab-mechanisms.md)：详细的解释与范围。
- [基准测试工作表](reference/benchmark-record.md)：比较等量工作。
- [证据与隐私](reference/evidence-security.md)：私下保留原始结果并分享脱敏摘要。
- [术语表](GLOSSARY.md)：全课程使用的术语。

