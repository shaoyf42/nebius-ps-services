> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/13_loss_masking.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-13-decide-which-tokens-contribute-to-the-training-loss"></a>

# 实验 13：决定哪些 token 参与训练损失

提示词文本和填充可能出现在批次中，但并非预期训练目标。本实验构造两个较短的因果序列，并显式屏蔽选定标签。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/13_loss_masking.sbatch --workload small

# Optional profiling
sbatch slurm/13_loss_masking.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/13_loss_masking/jobs/<JOB_ID>/result.json
```

监督边界是目标的一部分。

