> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/35_inference_basics.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-35-trace-fixed-parameter-autoregressive-inference"></a>

# 实验 35：跟踪固定参数的自回归推理

本练习演示模型参数保持不变的同时，重复预测如何创建 token 序列。它使用明确的四 token 词表与固定的下一 token 得分表，因此每个决策均可手工检查。正常执行默认使用 CPU；使用 --device cuda 选择可选 GPU 路径，该路径由外部诊断工具捕获。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/35_inference_basics.sbatch --device cpu --workload small

# Optional profiling
sbatch slurm/35_inference_basics.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/35_inference_basics/jobs/<JOB_ID>/result.json
```

推理使用固定的已学习参数，同时改变请求状态。

