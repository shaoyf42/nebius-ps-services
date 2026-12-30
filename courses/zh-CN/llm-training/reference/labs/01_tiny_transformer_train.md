> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/01_tiny_transformer_train.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-01-trace-a-complete-tiny-transformer-training-step"></a>

# 实验 01：追踪一个完整的微型 Transformer 训练步

训练步将 token ID 转化为预测，评估预测误差，传播梯度及更新参数。本实验缩小整个循环的规模，使其可在一块 H100 上检查。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/01_tiny_transformer_train.sbatch --workload small

# Optional profiling
sbatch slurm/01_tiny_transformer_train.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/01_tiny_transformer_train/jobs/<JOB_ID>/result.json
```

训练验收需要可观察的学习信号和状态变化，而不只是完成循环。

