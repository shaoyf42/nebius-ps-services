> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/17_sampling_semantics.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-17-compare-greedy-and-seeded-stochastic-generation"></a>

# 实验 17：比较贪心与带种子的随机生成

生成设置同时改变输出行为和所执行的工作量，因此性能比较必须明确声明这些设置。本实验基于固定版本的模型比较贪心解码和带种子的随机生成配置。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/17_sampling_semantics.sbatch --workload small --max-new-tokens 32

# Optional profiling
sbatch slurm/17_sampling_semantics.sbatch --workload small --max-new-tokens 32 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/17_sampling_semantics/jobs/<JOB_ID>/result.json
```

计时比较之前，固定采样和停止语义。

