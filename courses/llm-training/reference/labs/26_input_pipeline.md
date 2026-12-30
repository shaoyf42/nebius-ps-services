> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/26_input_pipeline.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-26-diagnose-a-slow-training-data-producer"></a>

# 实验 26：诊断缓慢的训练数据生产者

即使模型本身高效，训练加速器也可能因为下一批次尚未就绪而等待。本实验使用确定性样本标识和可配置的生产延迟，将串行生产者与使用 worker 预取的数据加载进行比较。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/26_input_pipeline.sbatch --workload small --workers 2 --prefetch 2

# Optional profiling
sbatch slurm/26_input_pipeline.sbatch --workload small --workers 2 --prefetch 2 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/26_input_pipeline/jobs/<JOB_ID>/result.json
```

输入优化必须保持数据完整性及顺序语义。

