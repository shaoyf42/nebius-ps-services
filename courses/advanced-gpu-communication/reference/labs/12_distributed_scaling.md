> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/12_distributed_scaling.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-12-compare-one-gpu-with-two-node-ddp"></a>

# 实验 12：比较单 GPU 与双节点 DDP

增加 GPU 既增加计算能力，也增加通信工作量。本实验在保持全局批大小不变的条件下，在单 GPU 和双节点 DistributedDataParallel 中分别运行一个范围受限的训练步。正常执行使用一块 GPU；--experiment two-node 和 Systems 使用两个节点。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/12_distributed_scaling.sbatch --workload small --global-batch 64

# Optional profiling
sbatch slurm/12_distributed_scaling.sbatch --workload small --global-batch 64 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/12_distributed_scaling/jobs/<JOB_ID>/result.json
```

扩展性是具有明确工作负载约束的端到端属性。

