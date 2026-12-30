> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/27_fused_graph_trace.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-27-separate-compiled-expressions-from-captured-training-steps"></a>

# 实验 27：区分已编译的表达式和已捕获的训练步

编译和 CUDA Graph 优化执行的不同部分，不应视为一个不可区分的功能。本实验分别检查已编译表达式和已捕获的固定形状训练更新。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/27_fused_graph_trace.sbatch --workload small

# Optional profiling
sbatch slurm/27_fused_graph_trace.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/27_fused_graph_trace/jobs/<JOB_ID>/result.json
```

使机制、正确性和测量范围保持一致。

