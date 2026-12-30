> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/08_distributed_collectives.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-08-measure-a-two-node-nccl-all-reduce"></a>

# 实验 08：测量双节点 NCCL AllReduce

分布式工作推进的速度受所需数据交换速度限制。本实验对两节点上的已知张量执行规约，并测量消息大小如何影响完成时间。对于基础课作业，运行本实验前，请阅读至第 12 课，并在已准备、已验证的 16 块 H100 互连环境上完成实验 02 的布置及正确性检查。优化课、专项课程、实验 01 和实验 03–07 均不是前置条件。所提供的启动器会预留整个互连资源，但仅两个 rank 参与；随后返回基础课完成第 12 课。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/08_distributed_collectives.sbatch --workload small --payload-mib 4

# Optional profiling
sbatch slurm/08_distributed_collectives.sbatch --workload small --payload-mib 4 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/08_distributed_collectives/jobs/<JOB_ID>/result.json
```

只有明确拓扑、消息大小和计时操作，集合通信速率才具有意义。

