> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/04_inference_readiness.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-04-verify-the-two-node-inference-mechanics-platform"></a>

# 实验 04：验证双节点推理机制平台

在评估模型切分或服务行为之前，分布式推理要求工作节点正确布置。本实验检查双节点 H100 资源分配及结果已知的 NCCL 集合通信，而不启动推理引擎。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/04_inference_readiness.sbatch --workload small

# Optional profiling
sbatch slurm/04_inference_readiness.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/04_inference_readiness/jobs/<JOB_ID>/result.json
```

分布式就绪需要通过多项检查。

