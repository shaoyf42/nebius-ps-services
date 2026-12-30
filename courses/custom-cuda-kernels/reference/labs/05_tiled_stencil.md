> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/05_tiled_stencil.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-05-reuse-neighboring-values-with-a-shared-memory-halo"></a>

# 实验 05：通过共享内存 halo 复用邻域值

模板计算从邻近输入值计算每个输出，所以相邻线程可以复用大量相同数据。本实验使用共享分块和两个 halo 值实现一维三点模板计算。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/05_tiled_stencil.sbatch --workload small

# Optional profiling
sbatch slurm/05_tiled_stencil.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/05_tiled_stencil/jobs/<JOB_ID>/result.json
```

共享内存分块显式实现复用，但增加同步及 halo 开销。

