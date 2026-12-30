> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/03_compile_fusion.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-03-compare-eager-and-compiled-pointwise-execution"></a>

# 实验 03：比较即时与编译的逐元素执行

多个逐元素操作可能反复读写中间张量。编译可能组合这些工作，减少启动或内存流量。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/03_compile_fusion.sbatch --workload small

# Optional profiling
sbatch slurm/03_compile_fusion.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/03_compile_fusion/jobs/<JOB_ID>/result.json
```

融合减少逻辑中间流量；需要性能分析来确定实际 HBM 流量。

