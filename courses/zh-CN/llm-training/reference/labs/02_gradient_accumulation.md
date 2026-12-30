> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/02_gradient_accumulation.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-02-trade-microbatch-size-for-peak-memory"></a>

# 实验 02：用微批次大小换取峰值内存降低

当完整批次无法放入内存时，梯度累积可以在更新前将其工作划分为较小微批次。本实验在固定形状的 MLP 回归问题上比较完整批次梯度和累积梯度。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/02_gradient_accumulation.sbatch --workload small

# Optional profiling
sbatch slurm/02_gradient_accumulation.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/02_gradient_accumulation/jobs/<JOB_ID>/result.json
```

仅在正确加权且更新边界正确时，累积才能保持目标不变。

