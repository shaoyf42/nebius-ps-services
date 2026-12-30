> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/labs/05_roofline_microbench.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-05-contrast-memory-oriented-and-compute-oriented-work"></a>

# 实验 05：对比内存导向和计算导向的工作

Roofline 推理从统计工作与数据移动量开始，再观察实际速度。本实验提供两个对照点：逐元素向量表达式与矩阵乘法。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/05_roofline_microbench.sbatch --workload small

# Optional profiling
sbatch slurm/05_roofline_microbench.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/05_roofline_microbench/jobs/<JOB_ID>/result.json
```

这是一个两点分类练习。

