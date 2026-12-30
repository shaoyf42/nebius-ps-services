> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/18_padding_bucketing.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-18-reduce-padded-prefill-work-with-length-buckets"></a>

# 实验 18：通过长度分桶减少填充的 Prefill 工作量

当一个提示词比其他提示词长很多时，单个矩形批次可能浪费大量工作。本实验比较一个填充的 Prefill 批次与包含相同提示词的两个长度桶。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/18_padding_bucketing.sbatch --workload small

# Optional profiling
sbatch slurm/18_padding_bucketing.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/18_padding_bucketing/jobs/<JOB_ID>/result.json
```

只有保持语义且在所选度量边界上改善性能时，长度分组才有用。

