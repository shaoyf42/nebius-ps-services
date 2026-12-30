> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/15_tail_load_balance.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-15-distinguish-task-imbalance-from-partial-grid-waves"></a>

# 实验 15：区分任务不均衡与部分网格波次

即使大部分工作已完成，一个耗时较长的最终任务也可能延迟完成，而部分网格波次则可能使 SM 容量闲置。本实验使用并发 GEMM 和 Triton 波次探针分别探索这些影响。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/15_tail_load_balance.sbatch --workload small

# Optional profiling
sbatch slurm/15_tail_load_balance.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/15_tail_load_balance/jobs/<JOB_ID>/result.json
```

模型给出的总完成时间是乐观估计；此诊断不能证明重新分组具有因果加速收益。

