> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/23_inference_expert_parallel.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-23-route-inference-tokens-to-expert-owners"></a>

# 实验 23：将推理 token 路由到持有专家的 rank

专家并行推理将 token 发送给持有其选定专家的 rank，并将输出恢复为原始顺序。本实验在两个 H100 节点上实现此往返过程并报告专家负载均衡。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/23_inference_expert_parallel.sbatch --workload small

# Optional profiling
sbatch slurm/23_inference_expert_parallel.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/23_inference_expert_parallel/jobs/<JOB_ID>/result.json
```

EP 的性能同时取决于路由成本与专家负载均衡。

