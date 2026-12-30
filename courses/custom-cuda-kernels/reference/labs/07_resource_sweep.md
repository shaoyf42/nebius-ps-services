> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/07_resource_sweep.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-07-relate-block-size-live-state-and-occupancy-limits"></a>

# 实验 07：关联线程块大小、活跃状态和占用率限制

更多驻留线程束有助于隐藏延迟，但内核的寄存器、局部存储和线程块配置约束驻留能力。本实验扫描不同线程块大小，并单独增加每线程状态。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/07_resource_sweep.sbatch --workload small

# Optional profiling
sbatch slurm/07_resource_sweep.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/07_resource_sweep/jobs/<JOB_ID>/result.json
```

针对瓶颈进行资源调优，而非追求最大占用率百分比。

