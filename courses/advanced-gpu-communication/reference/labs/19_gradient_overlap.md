> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/19_gradient_overlap.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-19-reduce-gradients-when-they-become-ready"></a>

# 实验 19：梯度就绪时即进行规约

反向传播在不同时间产生不同参数的梯度，由此可以在后续计算继续进行时通信较早产生的梯度。本实验比较两个 H100 节点上的串行规约与梯度就绪后异步规约。Compute 捕获配套的本地反向传播；Systems 捕获分布式重叠。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/19_gradient_overlap.sbatch --workload small

# Optional profiling
sbatch slurm/19_gradient_overlap.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/19_gradient_overlap/jobs/<JOB_ID>/result.json
```

有效重叠由依赖关系和关键路径决定。

