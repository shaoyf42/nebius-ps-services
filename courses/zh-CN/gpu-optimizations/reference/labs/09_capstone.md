> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/09_capstone.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-09-build-a-causal-compilation-experiment"></a>

# 实验 09：构建因果编译实验

本综合实验将有前景的优化转化为受控比较。你将针对相同的 BF16 矩阵乘法及激活流水线评估即时与编译执行，保持形状、输入、驻留状态和数学工作不变。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/09_capstone.sbatch --workload small

# Optional profiling
sbatch slurm/09_capstone.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/09_capstone/jobs/<JOB_ID>/result.json
```

因果报告结合受控工作、正确性、重复观测和机制。

