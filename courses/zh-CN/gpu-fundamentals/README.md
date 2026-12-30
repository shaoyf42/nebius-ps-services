> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/README.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="gpu-fundamentals"></a>

# GPU 基础

[阅读课程](COURSE.md) · 预计指导学习时间：**21 小时**。

建立 GPU 执行、内存、精度与通信的心智模型。
首先阅读 [GPU 性能工具](../gpu-performance-tools/COURSE.md) 和
[面向 GPU 性能工程的 PyTorch](../pytorch-gpu-performance-engineering/COURSE.md)；
掌握基础 Python 和 Linux 知识即可开始。

<a name="learning-route"></a>

## 学习路线

依次学习 CPU/GPU 协作和计时、软件栈和执行栈、内存与占用率，再学习访问模式、精度、Roofline 和只读健康检查。实验编号用于识别文件，而非执行顺序。

- 第 3 课后，解释 CPU 到设备的路径和可信的计时器。
- 第 7 课后，区分内存布局、活动通道和线程块驻留。
- 第 10 课后，先推导 Roofline 上界，再比较测量值。

<a name="before-the-first-lab"></a>

## 首次实验之前

每个本地实验使用一张完整的非 MIG H100。符合条件的高级集群也可提供这种单 GPU 分配。遵循[实验指南](../lab-guide.md#lab-preparation)，查看[版本与环境](VERSIONS.md)，然后从本课程目录运行。
成功完成实验 10 后，再提交实验 01：

```bash
sbatch slurm/10_compatibility_stack.sbatch --workload small
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small
```

实验 01 诊断时，添加 `--profiler all` 先运行 Systems，再运行 Compute。
在准确对应的作业 `result.json` 中检查两个阶段的状态和报告路径；
性能分析期间的计时用于诊断，不能代替普通基准测试。

阅读第 12 课后，完成
[高级实验 02](../advanced-gpu-communication/reference/labs/02_collective_readiness.md)，
检查其放置和正确性结果，再运行
[高级实验 08](../advanced-gpu-communication/reference/labs/08_distributed_collectives.md)。
本任务要求共享准备以及高级课程符合条件的十六张 H100 互联结构；两个单 GPU TCP 工作节点不满足该路径要求。
优化课程、训练或推理专项课程，以及高级实验 01 和 03–07 都不是这两个实验的前置条件。之后回到这里完成基础课程。

<a name="completion"></a>

## 完成标准

完成本地实验及其正确性检查。结合计时、硬件和健康证据解释测量结果，区分观察、推断和未经验证的假设。

核心路线之后，可使用[下一步学什么](NEXT-STEPS.md)进行可选阅读。

<a name="reference-guides"></a>

## 参考指南

- [版本与环境](VERSIONS.md)：运行时标识和认证范围。
- [就绪检查](reference/cluster-smoke-test.md)：解读结果前的检查。
- [实验机制与证据](reference/lab-mechanisms.md)：解读示例和范围。
- [基准测试记录表](reference/benchmark-record.md)：比较等量工作。
- [证据与隐私](reference/evidence-security.md)：私下保存原始结果并共享脱敏摘要。
- [术语表](GLOSSARY.md)：贯穿课程的术语。

