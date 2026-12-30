> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/29_quantization.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-29-inspect-quantized-weight-and-kv-storage-mechanics"></a>

# 实验 29：检查量化权重和 KV 存储机制

量化可以减少所存储的有效数据大小，但增加缩放元数据、转换工作及数值误差。本实验实现对称 INT8 权重和 KV 表示，并将其重建结果与 BF16 参考进行比较。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/29_quantization.sbatch --workload small

# Optional profiling
sbatch slurm/29_quantization.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/29_quantization/jobs/<JOB_ID>/result.json
```

将表示、算子内核支持、分配、延迟和质量的主张区分开。

