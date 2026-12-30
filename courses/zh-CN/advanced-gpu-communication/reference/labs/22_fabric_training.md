> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/22_fabric_training.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-22-tune-microbatching-at-fixed-global-batch"></a>

# 实验 22：固定全局批大小，调优微批处理

数据并行复制模型并切分样本。在本实验中，你将测量基线、检查证据，并在保持有效工作量不变的情况下改变一个控制项。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/22_fabric_training.sbatch --workload small --microbatch 1

# Optional profiling
sbatch slurm/22_fabric_training.sbatch --workload small --microbatch 1 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/22_fabric_training/jobs/<JOB_ID>/result.json
```

读取所选微批大小的训练步耗时与正确性结果；仅比较有效训练工作量相同的运行。

