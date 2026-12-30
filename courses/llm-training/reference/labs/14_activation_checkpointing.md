> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/14_activation_checkpointing.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-14-compare-checkpointing-on-alternate-blocks-and-all-blocks"></a>

# 实验 14：比较交替块与所有块的检查点

激活值检查点在反向传播期间重计算选定的前向工作，而不是保留每个中间值，从而节省内存。本实验比较三个等价工作量的微型 Transformer 路径，检查损失及全部可训练参数的梯度。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/14_activation_checkpointing.sbatch --workload small

# Optional profiling
sbatch slurm/14_activation_checkpointing.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/14_activation_checkpointing/jobs/<JOB_ID>/result.json
```

这一等价工作量的前向/反向比较排除了优化器工作和优化器状态；未测试优化器更新等价性。

