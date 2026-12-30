> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/20_parallelism_mechanics.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-20-follow-pipeline-and-context-partitions-through-backward"></a>

# 实验 20：跟踪反向传播中的流水线与上下文切分

流水线并行切分模型层，而上下文并行切分序列位置。本实验特意采用较小的计算规模，在两个 rank 上展示两者的所有权及梯度机制。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/20_parallelism_mechanics.sbatch --workload small

# Optional profiling
sbatch slurm/20_parallelism_mechanics.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/20_parallelism_mechanics/jobs/<JOB_ID>/result.json
```

并行机制始于明确状态和张量所有权。

