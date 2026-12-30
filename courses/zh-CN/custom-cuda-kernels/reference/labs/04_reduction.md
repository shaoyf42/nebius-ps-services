> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/04_reduction.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-04-compare-atomic-hierarchical-and-cub-reductions"></a>

# 实验 04：比较原子、分层和 CUB 归约

归约将大量输入组合为较小输出，因此争用和聚合策略很重要。本实验采用每元素一次原子操作、线程束/块级聚合后每块一次原子操作，以及 CUB 有维护保障的设备级归约对向量求和。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/04_reduction.sbatch --workload small

# Optional profiling
sbatch slurm/04_reduction.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/04_reduction/jobs/<JOB_ID>/result.json
```

编写更多自定义归约代码之前，使用分层聚合并与有维护保障的原语进行比较。

