> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/16_fsdp2_train.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-16-observe-fsdp2-sharded-training-state"></a>

# 实验 16：观察 FSDP2 的分片训练状态

全分片数据并行通过分布参数、梯度与优化器状态，减少每个 rank 常驻状态，但计算仍需以适当方式聚合并实际获得参数。本实验在两个 H100 节点上对微型 Transformer 应用 FSDP2。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/16_fsdp2_train.sbatch --workload small

# Optional profiling
sbatch slurm/16_fsdp2_train.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/16_fsdp2_train/jobs/<JOB_ID>/result.json
```

根据状态布置和关键路径模型来选择分片策略。

