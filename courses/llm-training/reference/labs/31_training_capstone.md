> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/31_training_capstone.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-31-validate-an-optimization-across-complete-training-updates"></a>

# 实验 31：在完整训练更新上验证一项优化

本综合实验比较基线线性训练步和采用库中偏置路径的候选训练步，同时保持预期更新不变。你将结合正确性、重复计时、内存峰值以及明确的 FLOP 核算，形成限定范围的决策。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/31_training_capstone.sbatch --workload small --variant-order baseline-first

# Optional profiling
sbatch slurm/31_training_capstone.sbatch --workload small --variant-order baseline-first --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/31_training_capstone/jobs/<JOB_ID>/result.json
```

交付一份报告，包含不变量、数值验收门槛、全部试验、机制、局限性以及一个被拒绝的假设。

