> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/07_grpo_trainer.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-07-verify-the-grpo-generation-to-update-loop"></a>

# 实验 07：验证 GRPO 从生成到更新的循环

目标公式只是奖励引导训练的一部分：系统必须生成补全结果、对其评分、计算损失、传播梯度并更新参数。本实验用固定版本的小模型和 LoRA 适配器练习该循环。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/07_grpo_trainer.sbatch --workload small --steps 3

# Optional profiling
sbatch slurm/07_grpo_trainer.sbatch --workload small --steps 3 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/07_grpo_trainer/jobs/<JOB_ID>/result.json
```

小型系统测试应具有可控信号和可观察的状态转换。

