> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/34_policy_equivalence_client.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-34-preserve-outputs-while-changing-a-serving-policy"></a>

# 实验 34：改变服务策略时保持输出

调度或缓存策略不应在看似改善延迟的同时悄悄改变预期的贪心响应。本实验为一个策略方案收集贪心响应摘要。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/34_policy_equivalence_client.sbatch --workload small

# Optional profiling
sbatch slurm/34_policy_equivalence_client.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/34_policy_equivalence_client/jobs/<JOB_ID>/result.json
```

服务策略优化除了计时，还需要明确的语义门槛。

