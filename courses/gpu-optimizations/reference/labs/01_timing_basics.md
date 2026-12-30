> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/01_timing_basics.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-01-compare-cpu-timers-and-cuda-events"></a>

# 实验 01：比较 CPU 计时器与 CUDA 事件

本实验以三种方式测量同一个 GPU 操作，揭示一种常见基准测试错误：仅计量主机提交异步工作的时间。你将比较未同步的主机时间、同步后的主机时间和 CUDA 事件时间。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/01_timing_basics.sbatch --workload small

# Optional profiling
sbatch slurm/01_timing_basics.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/01_timing_basics/jobs/<JOB_ID>/result.json
```

CUDA 事件间隔可能包含空闲间隙；比较具名的主机与事件计时边界。

