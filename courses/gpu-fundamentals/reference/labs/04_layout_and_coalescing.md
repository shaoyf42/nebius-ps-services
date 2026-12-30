> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/labs/04_layout_and_coalescing.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-04-evaluate-strided-access-and-the-cost-of-repacking"></a>

# 实验 04：评估跨步访问与重新打包的成本

张量形状无法揭示相邻值在内存中的排列方式。本实验在保留各情况数学含义的前提下，对比连续张量、转置产生的跨步视图和该视图的连续副本。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/04_layout_and_coalescing.sbatch --workload small

# Optional profiling
sbatch slurm/04_layout_and_coalescing.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/04_layout_and_coalescing/jobs/<JOB_ID>/result.json
```

优化完整数据路径，而非只优化一次看似无成本的转换后的操作。

