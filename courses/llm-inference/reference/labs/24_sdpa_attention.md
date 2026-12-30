> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/24_sdpa_attention.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-24-compare-materialized-attention-with-sdpa-dispatch"></a>

# 实验 24：比较显式物化注意力与 SDPA 分派

注意力既可以物化大型分数矩阵，也可以采用更节省内存、无需保留完整矩阵的实现。本实验在类似 Prefill 和 Decode 的形状上比较显式参考实现与 PyTorch 缩放点积注意力。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/24_sdpa_attention.sbatch --workload small

# Optional profiling
sbatch slurm/24_sdpa_attention.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/24_sdpa_attention/jobs/<JOB_ID>/result.json
```

注意力优化取决于阶段与形状。

