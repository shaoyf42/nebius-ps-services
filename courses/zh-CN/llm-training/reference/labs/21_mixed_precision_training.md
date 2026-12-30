> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/21_mixed_precision_training.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-21-validate-precision-changes-across-a-full-training-update"></a>

# 实验 21：验证精度变更对完整训练更新的影响

精度变更影响的不只是前向 logits：梯度和优化器更新也可能发生变化。本实验从相同初始状态和数据出发，比较 FP32、BF16 和经过缩放的 FP16 微型 Transformer 训练步。

<a name="diagram"></a>

## 图示

![一个优化器步中的训练内存账本](../../../../llm-training/reference/diagrams/training-memory-ledger-across-one-optimizer-step.svg)

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/21_mixed_precision_training.sbatch --workload small

# Optional profiling
sbatch slurm/21_mixed_precision_training.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/21_mixed_precision_training/jobs/<JOB_ID>/result.json
```

精度选择需要明确的误差、状态更新和性能证据。

