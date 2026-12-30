> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/labs/02_tensor_core_precision.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-02-compare-matrix-precision-error-and-throughput"></a>

# 实验 02：对比矩阵精度、误差和吞吐量

降低精度可以启用更快的矩阵路径，但更快的乘法只有在数值误差可接受时才有用。本实验对比 H100 上四种具体的 PyTorch 矩阵乘法模式。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/02_tensor_core_precision.sbatch --workload small

# Optional profiling
sbatch slurm/02_tensor_core_precision.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/02_tensor_core_precision/jobs/<JOB_ID>/result.json
```

相对 FP32 highest 精度策略参考值比较不同精度的吞吐量和误差。

