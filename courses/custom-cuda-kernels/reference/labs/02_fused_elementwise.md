> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/02_fused_elementwise.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-02-remove-an-intermediate-with-elementwise-fusion"></a>

# 实验 02：通过逐元素融合消除一个中间结果

两个简单内核可能在搬运中间值上花费的时间比执行算术更多。本实验使用相应输入，比较独立的逐元素阶段与融合的缩放/偏置/ReLU 计算。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/02_fused_elementwise.sbatch --workload small

# Optional profiling
sbatch slurm/02_fused_elementwise.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/02_fused_elementwise/jobs/<JOB_ID>/result.json
```

只有在不违反语义或资源约束的前提下消除显著开销，融合才有价值。

