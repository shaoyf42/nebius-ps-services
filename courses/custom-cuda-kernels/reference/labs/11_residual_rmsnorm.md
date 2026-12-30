> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/11_residual_rmsnorm.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-11-fuse-residual-addition-with-row-wise-rms-normalization"></a>

# 实验 11：融合残差加法与逐行 RMS 归一化

残差加法后接 RMSNorm 是常见的 Transformer 数据路径，在将值写回内存之前存在复用机会。本实验实现小型 FP32 融合行内核，并依据 CPU 参考实现进行验证。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/11_residual_rmsnorm.sbatch --workload small

# Optional profiling
sbatch slurm/11_residual_rmsnorm.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/11_residual_rmsnorm/jobs/<JOB_ID>/result.json
```

通过带步幅的每线程列循环、尾部掩码、部分和归约与 FP32 累加拓展适用范围。

