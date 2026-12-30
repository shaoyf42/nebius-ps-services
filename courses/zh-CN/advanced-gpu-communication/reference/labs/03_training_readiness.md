> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/03_training_readiness.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-03-verify-the-distributed-training-allocation"></a>

# 实验 03：验证分布式训练资源分配

训练正确性取决于每个进程是否占有预期设备并参与同一通信组。本实验在两台各配备八块 H100 的工作节点上各检查一个参与计算的 GPU rank，在 DDP、FSDP2 或并行机制实验之前，每个工作节点使用一个参与 rank。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/03_training_readiness.sbatch --workload small

# Optional profiling
sbatch slurm/03_training_readiness.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/03_training_readiness/jobs/<JOB_ID>/result.json
```

平台就绪是必要条件，但并不能验证训练算法。

