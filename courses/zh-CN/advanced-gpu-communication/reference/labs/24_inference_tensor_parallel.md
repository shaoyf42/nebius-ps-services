> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/24_inference_tensor_parallel.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-24-compare-inference-tensor-partition-communication-patterns"></a>

# 实验 24：比较推理张量切分的通信模式

张量并行可以跨 GPU 切分层权重，但必须正确组装部分输出。本实验在两个 H100 rank 上展示列并行和行并行的线性层推理，并将两者与完整权重参考结果比较。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/24_inference_tensor_parallel.sbatch --workload small

# Optional profiling
sbatch slurm/24_inference_tensor_parallel.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/24_inference_tensor_parallel/jobs/<JOB_ID>/result.json
```

这些张量并行机制的耗时并不代表真实服务的 TTFT（首 token 延迟）。

