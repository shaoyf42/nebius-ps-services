> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/cluster-smoke-test.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="cluster-smoke-test-runbook"></a>

# 集群冒烟测试操作手册

**硬件范围：**本地 GPU 检查使用一张完整、非 MIG H100。符合条件的高级集群可提供单 GPU 分配。分布式工作遵循高级课程的独立互联验证。

在 `gpu-fundamentals` 课程根目录运行，使用 [VERSIONS.md](../VERSIONS.md) 中描述的预备运行时；启动器自动恢复它。私下保存每个 Slurm 输出文件和 JSON 结果；切勿覆盖此前运行。仅共享符合 [evidence-security.md](evidence-security.md) 的脱敏摘要。

完成[实验指南](../../lab-guide.md#lab-preparation)中的共享软件准备。查看其完成摘要并在提交之前遵循实验指南关于失败或硬件跳过的指导。将运行时证据保留在这些私有结果目录中。

本手册是完整的平台资格验证清单，而非教学顺序。按[课程](../COURSE.md)中学习路线进行学习。首次本地实验前运行实验 10；后续关卡检查所用的额外机制。

<a name="check-the-local-runtime"></a>

## 检查本地运行时

```bash
sbatch slurm/10_compatibility_stack.sbatch --workload small
```

继续之前确认成功完成，以及记录的设备/运行时。

<a name="isolate-one-gpu-fundamentals"></a>

## 隔离单 GPU 基础实验

按照以下顺序提交：

```bash
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small
sbatch slurm/02_tensor_core_precision.sbatch --workload small
sbatch slurm/03_transfer_and_pinning.sbatch --workload small
sbatch slurm/04_layout_and_coalescing.sbatch --workload small
sbatch slurm/05_roofline_microbench.sbatch --workload small
sbatch slurm/07_async_streams.sbatch --workload small
sbatch slurm/08_operator_to_kernels.sbatch --workload small
sbatch slurm/09_triton_launch_geometry.sbatch --workload small
```

对每个作业，先写预测，要求实验的正确性结果，并比较分布而非单个样本。实验 04 应保留逻辑布局、步长、原始操作时间分布、基于逻辑输入/输出字节数的带宽估算、重新打包复制成本和算出的复用收支平衡点。重新打包后操作没有更快的结果也是有效证据，必须报告不存在有限的收支平衡点。

<a name="broaden-only-after-smoke-passes"></a>

## 仅在冒烟测试通过后扩大范围

使用选定实验支持的 `small` 或 `large` 配置重复实验。每次改变一个因素。dtype、形状、rank 数、功率状态、进程放置或软件版本改变时，开启新的比较序列。

<a name="compatibility-scheduling-and-read-only-health"></a>

## 兼容性、调度与只读健康状况

```bash
sbatch slurm/11_scheduler_tail.sbatch --workload small
sbatch slurm/12_read_only_health.sbatch --workload small
```

分别记录 wheel/运行时/驱动/工具包角色。通道工作模型保持总有效工作量不变；网格尾部探针保持每程序工作量不变，但改变程序总数。在结果中保留此区别及声明的 SM 数。只读健康证据不得更改时钟、共享模式或错误状态。缺失运维字段表示证据不可用。结合计时检查健康变化，而非将慢速运行归因于某个孤立计数器。

<a name="distributed-practice"></a>

## 分布式实践

使用[高级实验](../../advanced-gpu-communication/COURSE.md)，在符合条件的双工作节点、十六张 H100 互联结构上进行放置、传输、集合通信和应用检查。遵循其各实验专属的验收标准；两个单 GPU TCP 工作节点不能证明互联性能。这些检查不是上述本地实验的关卡。

