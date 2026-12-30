> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/05_transport_readiness.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-05-establish-the-optimization-platform-contract"></a>

# 实验 05：建立优化平台的约束条件

只有明确执行平台及其正常运行状态，优化比较才具有可解释性。本实验验证分布式练习使用的高级双节点 H100 互连结构，包括 rank 布置及已知的集合通信结果。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/05_transport_readiness.sbatch --workload small

# Optional profiling
sbatch slurm/05_transport_readiness.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/05_transport_readiness/jobs/<JOB_ID>/result.json
```

预检查将平台就绪与应用性能区分开来。

