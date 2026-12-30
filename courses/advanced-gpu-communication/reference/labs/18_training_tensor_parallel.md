> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/18_training_tensor_parallel.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-18-partition-a-linear-layer-and-verify-its-backward-pass"></a>

# 实验 18：切分线性层并验证其反向传播

张量并行切分层内计算，而非将独立样本分配给完整模型副本。本实验在两个 H100 rank 间切分线性运算，并与完整副本参考对照检查前向输出、梯度和更新。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/18_training_tensor_parallel.sbatch --workload small

# Optional profiling
sbatch slurm/18_training_tensor_parallel.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/18_training_tensor_parallel/jobs/<JOB_ID>/result.json
```

TP 改变层内的张量所有权及通信依赖。

