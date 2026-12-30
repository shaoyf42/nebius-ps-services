> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/32_learning_basics.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-32-learn-a-weight-and-separate-training-from-inference"></a>

# 实验 32：学习一个权重并区分训练和推理

第一项练习在不使用 Transformer、下载模型或服务的情况下使学习可见。标量模型预测 weight × input（权重 × 输入值）。普通执行默认使用 CPU；使用 --device cuda 启用可选 GPU 路径，由外部诊断工具进行捕获。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/32_learning_basics.sbatch --device cpu --workload small

# Optional profiling
sbatch slurm/32_learning_basics.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/32_learning_basics/jobs/<JOB_ID>/result.json
```

训练通过前向传播、损失、反向传播和优化器步骤改变参数。

