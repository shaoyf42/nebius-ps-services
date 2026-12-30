> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/README.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="gpu-performance-optimization"></a>

# GPU 性能优化

[阅读课程](COURSE.md) · 预计指导学习时间：**44 小时**。

学习如何找出瓶颈、改变一个因素并判断结果是否值得保留该改动。先学习 GPU 基础课程；使用 [GPU 性能工具](../gpu-performance-tools/COURSE.md) 学习性能分析器概念，并通过 [面向 GPU 性能工程的 PyTorch](../pytorch-gpu-performance-engineering/COURSE.md) 复习张量阅读方法。

<a name="learning-route"></a>

## 学习路线

依次学习测量（第 1–3 课）、本地优化（4–10）、通信与扩展（11–12）、库优先决策（13）、互连概念（14–16）。遵循各课对应的实验链接，而非按实验编号顺序执行。

- 第 3 课后，陈述瓶颈假设及能够证伪它的观测。
- 第 10 课后，区分工作负载空闲时间和调度器延迟。
- 使用实验 19 完成输入传输流水线，使用实验 20 完成输出传输与消费；验证每个输出，并计入最终排空。
- 在将调查扩展到互连网络之前，完成本地综合实验。

<a name="before-the-first-lab"></a>

## 首次实验之前

每个本地实验使用一块完整、非 MIG 模式的 H100；已验证的高级集群可以提供单 GPU 资源分配。遵循 [实验指南](../lab-guide.md#lab-preparation) 同步源码并准备可用实验软件。检查准备摘要中的失败或硬件跳过，再查看 [版本与环境](VERSIONS.md) 及 [就绪检查](reference/cluster-smoke-test.md)，然后运行：

```bash
sbatch slurm/01_timing_basics.sbatch --workload small
```

分布式传输、扩展与性能分析实践属于 [高级实验](../advanced-gpu-communication/COURSE.md)，该课程在这些实验之前验证双工作节点、十六块 H100 的互连网络。

<a name="completion"></a>

## 完成标准

完成有性能分析器证据支持的综合实验，包含基线、一项受控改动、正确性检查、独立重复测量，以及限定范围的保留/拒绝决策。诊断捕获用于解释行为；计时使用未开启性能分析器的运行。

核心路线之后的可选阅读见 [下一步去哪里](NEXT-STEPS.md)。

<a name="reference-guides"></a>

## 参考指南

- [版本与环境](VERSIONS.md)：运行时标识与验证限制。
- [就绪检查](reference/cluster-smoke-test.md)：解释结果前的检查。
- [实验机制与证据](reference/lab-mechanisms.md)：具体解释与适用范围。
- [基准测试工作表](reference/benchmark-record.md)：比较等价工作。
- [证据与隐私](reference/evidence-security.md)：私下保留原始结果并分享脱敏摘要。
- [术语表](GLOSSARY.md)：贯穿课程的术语。

