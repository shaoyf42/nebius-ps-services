> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/09_library_epilogue.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-09-compare-a-library-gemm-with-a-fused-epilogue"></a>

# 实验 09：比较库 GEMM 与融合尾处理

库可能已经很好地实现矩阵乘法本身，而之后的偏置及激活引入额外工作。本实验比较 cuBLAS 加独立偏置/ReLU 内核与固定源码版本的 CUTLASS 尾处理路径。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/09_library_epilogue.sbatch --workload small

# Optional profiling
sbatch slurm/09_library_epilogue.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/09_library_epilogue/jobs/<JOB_ID>/result.json
```

自定义周边工作时应保留优秀的 GEMM 实现。

