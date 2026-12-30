> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/labs/09_triton_launch_geometry.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-09-sweep-logical-work-per-triton-program"></a>

# 实验 09：扫描每个 Triton 程序的逻辑工作量

启动配置决定问题如何分配到多个 GPU 程序，以及最后一个不完整程序还剩多少工作。本 Python/Triton 实验扫描每程序的逻辑元素数，同时固定每程序四个线程束。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/09_triton_launch_geometry.sbatch --workload small

# Optional profiling
sbatch slurm/09_triton_launch_geometry.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/09_triton_launch_geometry/jobs/<JOB_ID>/result.json
```

启动配置调优必须维持索引和有效工作不变。

