> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/15_ddp_train.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-15-train-replicated-models-with-ddp"></a>

# 实验 15：使用 DDP 训练模型副本

DistributedDataParallel 允许每个 GPU 处理不同的数据，同时协调各模型副本的更新。本实验使用两个 H100 节点上各一个 rank 来训练微型语言模型。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/15_ddp_train.sbatch --workload small

# Optional profiling
sbatch slurm/15_ddp_train.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/15_ddp_train/jobs/<JOB_ID>/result.json
```

DDP 协调模型副本；它不会减少每个 rank 常驻的模型状态。

