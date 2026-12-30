> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/09_hf_prefill_decode.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-09-follow-real-model-prefill-and-continuation"></a>

# 实验 09：跟踪真实模型的 Prefill 和续写

首个生成 token 通常来自 Prefill 产生的最后一个位置的 logits。后续 token 需要消耗先前选出的 token，执行续写前向计算。下面的双 token 示例执行 Prefill 和一次续写计算。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/09_hf_prefill_decode.sbatch --workload small --new-tokens 2

# Optional profiling
sbatch slurm/09_hf_prefill_decode.sbatch --workload small --new-tokens 2 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/09_hf_prefill_decode/jobs/<JOB_ID>/result.json
```

对固定输出 token 预算比较 Prefill 与续写；这些模型计时不报告客户端边界的观测结果。

