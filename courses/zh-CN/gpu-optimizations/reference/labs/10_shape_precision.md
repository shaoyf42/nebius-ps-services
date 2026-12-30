> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/10_shape_precision.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-10-survey-library-behavior-across-shapes-and-dtypes"></a>

# 实验 10：调查不同形状与 dtype 的库行为

矩阵库的实现选择部分取决于形状和精度，因此接近的维度可能具有明显不同的性能。本实验调查矩阵宽度和 dtype，同时对照相应参考检查各结果。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/10_shape_precision.sbatch --workload small

# Optional profiling
sbatch slurm/10_shape_precision.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/10_shape_precision/jobs/<JOB_ID>/result.json
```

将每个形状与 dtype 和自己的正确性参考比较；不同维度代表不同工作量。

