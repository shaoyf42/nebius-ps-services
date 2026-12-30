> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/30_training_profiler.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-30-inspect-the-operators-in-a-tiny-training-step"></a>

# 实验 30：查看微型训练步中的算子

训练步性能分析有助于将前向传播、损失、反向传播和优化器工作与高开销算子联系起来。本实验捕获规模有限的微型模型训练步，并输出简短的算子摘要。普通执行使用内置 PyTorch 采集器；外部捕获会禁用它。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/30_training_profiler.sbatch --workload small

# Optional profiling
sbatch slurm/30_training_profiler.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/30_training_profiler/jobs/<JOB_ID>/result.json
```

性能分析提出因果假设，而非证明加速。

