> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/19_h2d_pipeline.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-19-overlap-h2d-copies-with-a-bounded-input-ring"></a>

# 实验 19：用有界输入环重叠 H2D 拷贝

非阻塞拷贝可以释放 CPU，同时 GPU 仍按顺序执行拷贝和内核。本实验区分这两种影响。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/19_h2d_pipeline.sbatch --mode serial --slots 2 --workload small

# Optional profiling
sbatch slurm/19_h2d_pipeline.sbatch --mode serial --slots 2 --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/19_h2d_pipeline/jobs/<JOB_ID>/result.json
```

主机异步、生产者预取和设备重叠是不同机制。

