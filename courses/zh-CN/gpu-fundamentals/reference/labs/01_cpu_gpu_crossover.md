> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/labs/01_cpu_gpu_crossover.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-01-find-the-cpugpu-crossover-for-vector-work"></a>

# 实验 01：找到向量工作在 CPU–GPU 间的性能交叉点

GPU 可以快速执行算术运算，却仍可能在应用比较中落败，因为传输数据与启动工作都需要时间。本实验对同一表达式 `x * y + x` 进行评估，分别在 CPU 上、已存储于 GPU 内存的张量上，以及包含输入输出传输的 GPU 上执行。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small

# Optional profiling
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/01_cpu_gpu_crossover/jobs/<JOB_ID>/result.json
```

放置决策不仅取决于算术速度，也取决于数据生命周期。

