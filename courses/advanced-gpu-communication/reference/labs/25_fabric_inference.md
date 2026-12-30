> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/25_fabric_inference.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-25-compare-request-replicas-with-tensor-parallel-decoding"></a>

# 实验 25：比较请求副本与张量并行解码

请求复制将不同请求分配给独立的完整权重模型副本。在本实验中，你将测量基线、检查证据，并在保持有效工作量不变的情况下改变一个控制项。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/25_fabric_inference.sbatch --workload small --placement replicated

# Optional profiling
sbatch slurm/25_fabric_inference.sbatch --workload small --placement replicated --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/25_fabric_inference/jobs/<JOB_ID>/result.json
```

读取所选布置方案的延迟与正确性；任何副本与分片的比较都必须保持工作负载相同。

