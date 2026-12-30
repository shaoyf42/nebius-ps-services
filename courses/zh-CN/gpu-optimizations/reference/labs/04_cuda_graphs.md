> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/04_cuda_graphs.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-04-replay-a-fixed-shape-workload-with-a-cuda-graph"></a>

# 实验 04：使用 CUDA Graph 重放固定形状工作负载

CUDA Graph 是设备操作及其依赖的可复用计划。捕获将兼容的工作记录到计划中；重放再次执行计划，而非返回缓存的输出值。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/04_cuda_graphs.sbatch --workload small

# Optional profiling
sbatch slurm/04_cuda_graphs.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/04_cuda_graphs/jobs/<JOB_ID>/result.json
```

只有通过固定形状正确性检查之后，才比较即时执行与图重放时间。

