> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/README.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="llm-training"></a>

# 大语言模型训练

[阅读课程](COURSE.md) · 预计指导学习时间：**52 小时**。

将训练目标与正确的更新、内存使用及 GPU 性能联系起来。先学习 GPU 基础和 GPU 性能优化。使用 [GPU 性能工具](../gpu-performance-tools/COURSE.md) 学习性能分析概念，并使用 [面向 GPU 性能工程的 PyTorch](../pytorch-gpu-performance-engineering/COURSE.md) 复习张量阅读方法。

<a name="learning-route"></a>

## 学习路线

从学习一个权重、分词、解码器及一次正确更新开始。随后学习恢复、内存、精度、重计算和数据流水线，再学习分布式训练、适配和综合实验。

- 第 4 课后，解释从标签到参数更新的路径，检查掩码及打包边界。
- 第 10 课后，在增加 rank 之前对单 GPU 的时间和内存进行归因。
- 第 13 课后，绘制状态放置及通信关键路径。
- SFT/LoRA 和 GRPO 实践可以在本地运行；分布式实践在 [高级实验](../advanced-gpu-communication/COURSE.md) 中单独进行资格验证。

<a name="before-the-first-lab"></a>

## 第一个实验之前

遵循 [实验指南](../lab-guide.md#lab-preparation) 和 [版本与环境](VERSIONS.md) 使用获准的运行时。本地 GPU 实验需要一块完整 H100；经过验证的高级集群可以提供这一资源分配。

第 1 课从 [实验 32](reference/labs/32_learning_basics.md) 开始，它是一项无需下载的 CPU 练习：在准备好的课程环境中执行 `"$COURSE_PYTHON" labs/32_learning_basics.py --device cpu`。完成第 1–4 课后，遵循 [实验 01](reference/labs/01_tiny_transformer_train.md) 开展首次 Transformer 运行：

```bash
sbatch slurm/01_tiny_transformer_train.sbatch --workload small
```

实验 22 是可选的 FP8 扩展。默认准备包括其隔离的 Transformer Engine 运行时。应分别验证其匹配的 PyTorch/CUDA 环境和硬件；仅安装并不意味着通过该验收门槛。

<a name="completion"></a>

## 完成课程

使用实验 31 的 trials 实验进行至少三次独立且无性能分析器的运行。撰写因果报告之前，要求梯度有限、更新有效、工作量等价、硬件/软件匹配。DDP 和 FSDP2 实践在经过验证的高速互连环境中通过高级实验 15–16 继续进行。

核心路线结束后，使用 [下一步学习方向](NEXT-STEPS.md) 开展可选阅读。

<a name="reference-guides"></a>

## 参考指南

- [版本与环境](VERSIONS.md)：运行时标识及资格验证范围。
- [就绪检查](reference/cluster-smoke-test.md)：解读结果之前执行的检查。
- [实验机制和证据](reference/lab-mechanisms.md)：详细解读及适用范围。
- [基准测试工作表](reference/benchmark-record.md)：比较等价工作量。
- [证据与隐私](reference/evidence-security.md)：私下保留原始结果，共享脱敏摘要。
- [术语表](GLOSSARY.md)：整个课程使用的术语。

