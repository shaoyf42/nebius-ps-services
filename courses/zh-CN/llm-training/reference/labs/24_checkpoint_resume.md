> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/24_checkpoint_resume.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-24-reproduce-the-next-update-after-checkpoint-restoration"></a>

# 实验 24：在还原检查点后重现下一次更新

仅保存权重不能保证恢复的训练沿同一路径进行。优化器状态和随机数生成器也影响下一批次和更新。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/24_checkpoint_resume.sbatch --workload small

# Optional profiling
sbatch slurm/24_checkpoint_resume.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/24_checkpoint_resume/jobs/<JOB_ID>/result.json
```

检查点正确性是重现的状态转换，而非仅保存一个文件。

