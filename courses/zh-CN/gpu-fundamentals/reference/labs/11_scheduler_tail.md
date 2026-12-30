> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/labs/11_scheduler_tail.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-11-separate-lane-utilization-from-grid-tail-behavior"></a>

# 实验 11：区分通道利用率与网格尾部行为

不均衡的工作可在多个层面浪费执行容量。本实验有意将线程束内循环工作的 Python 模型，与不完整网格波次的 H100 探针实验分开。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/11_scheduler_tail.sbatch --workload small

# Optional profiling
sbatch slurm/11_scheduler_tail.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/11_scheduler_tail/jobs/<JOB_ID>/result.json
```

解读测量到的调度尾部时，将模拟的总完成时间视为乐观估算。

