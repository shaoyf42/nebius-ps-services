> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/14_profiler_bottlenecks.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-14-diagnose-synchronization-launch-memory-and-compute-limits"></a>

# 实验 14：诊断同步、启动、内存和计算限制

本研讨实验提供四类瓶颈的受控示例，以练习选择正确证据。不是打开性能分析器猜测，而是选定一个案例，比较基线与候选方案，并解释因果变化。

<a name="diagram"></a>

## 图示

![在 Roofline 中读取算术强度和实际 TFLOP/s](../../../../gpu-optimizations/reference/diagrams/reading-arithmetic-intensity-and-achieved-tflop-per-second-on-a-roofline.svg)

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case sync --mode baseline

# Optional profiling
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case sync --mode baseline --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/14_profiler_bottlenecks/jobs/<JOB_ID>/result.json
```

每个案例写出一个假设、一个观察到的机制和一个限定范围的结论。

