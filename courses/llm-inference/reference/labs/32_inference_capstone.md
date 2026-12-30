> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/32_inference_capstone.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-32-build-a-causal-attention-optimization-report"></a>

# 实验 32：构建因果注意力优化报告

本综合项目有意复用实验 24 的显式注意力与 SDPA 的比较，并使用相同的 BF16 张量和数学掩码。实验 24 确定后端和数值行为；这里的新能力是基于独立试验、反转方案顺序以及通过证据验证的汇总结果，作出有充分依据的决策。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/32_inference_capstone.sbatch --workload small --variant-order baseline-first

# Optional profiling
sbatch slurm/32_inference_capstone.sbatch --workload small --variant-order baseline-first --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/32_inference_capstone/jobs/<JOB_ID>/result.json
```

交付一份边界明确且有机制证据支持的注意力报告。

