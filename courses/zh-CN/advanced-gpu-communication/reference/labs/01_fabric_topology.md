> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/01_fabric_topology.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-01-verify-the-gpu-fabric-and-rank-placement"></a>

# 实验 01：验证 GPU 互连结构和 rank 布置

一个 rank 是一个参与通信的进程，其本地 rank 用于选择所在节点上的 GPU。此就绪检查验证 rank 布置、GPU 链路，以及一个求和结果已知的小型 AllReduce。

<a name="diagram"></a>

## 示意图

![两个通信域](../../../../advanced-gpu-communication/reference/diagrams/fabric-boundaries.svg)

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/01_fabric_topology.sbatch --workload small

# Optional profiling
sbatch slurm/01_fabric_topology.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/01_fabric_topology/jobs/<JOB_ID>/result.json
```

解释 rank 记录、可见 GPU 链路与已知求和结果如何证明该资源分配已就绪。

