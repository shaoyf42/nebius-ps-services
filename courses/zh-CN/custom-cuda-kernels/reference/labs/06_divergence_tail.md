> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/06_divergence_tail.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-06-group-unequal-work-while-preserving-output-order"></a>

# 实验 06：对不等工作量分组并保留输出顺序

相邻通道执行不同工作量时，可能导致部分通道不活跃，而其他通道仍继续执行。本实验比较长短工作交替排列与重新分组的安排，保持分配给每个输入的计算不变。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/06_divergence_tail.sbatch --workload small

# Optional profiling
sbatch slurm/06_divergence_tail.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/06_divergence_tail/jobs/<JOB_ID>/result.json
```

只有完整成本有合理收益作为依据时，重新分组才有用。

