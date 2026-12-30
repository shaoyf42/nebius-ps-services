> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/22_transformer_engine_fp8.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-22-qualify-a-warmed-transformer-engine-fp8-recipe"></a>

# 实验 22：验证预热后的 Transformer Engine FP8 配方

FP8 执行依赖缩放及量化状态，而不是仅改变张量数据类型。本可选实验使用延迟缩放配方，比较 Transformer Engine 线性层上 BF16 和 FP8 的前向/反向行为。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/22_transformer_engine_fp8.sbatch --workload small

# Optional profiling
sbatch slurm/22_transformer_engine_fp8.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/22_transformer_engine_fp8/jobs/<JOB_ID>/result.json
```

FP8 结论必须对应确切的配方、工作负载和经过验证的环境。

