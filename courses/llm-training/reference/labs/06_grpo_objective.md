> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/06_grpo_objective.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-06-work-through-a-group-relative-policy-objective"></a>

# 实验 06：逐步分析组相对策略目标

GRPO 使用同一提示词的多个补全结果的奖励构建相对训练信号。本实验在小型 GPU 张量上单独测试目标，不加载语言模型。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/06_grpo_objective.sbatch --workload small

# Optional profiling
sbatch slurm/06_grpo_objective.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/06_grpo_objective/jobs/<JOB_ID>/result.json
```

该目标将相对奖励转化为受约束的更新信号。

