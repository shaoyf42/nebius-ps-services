> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/05_lora_sft.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-05-fine-tune-a-small-model-with-lora-adapters"></a>

# 实验 05：使用 LoRA 适配器微调小模型

LoRA 训练低秩适配器参数，同时保持大部分预训练权重冻结。本实验在固定版本的公开模型上执行短时监督微调，检查适配器是否获得梯度并确实发生变化。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/05_lora_sft.sbatch --workload small

# Optional profiling
sbatch slurm/05_lora_sft.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/05_lora_sft/jobs/<JOB_ID>/result.json
```

比较留出样本的预测及适配器更新；此内存中的练习仅屏蔽填充，不保存检查点。

