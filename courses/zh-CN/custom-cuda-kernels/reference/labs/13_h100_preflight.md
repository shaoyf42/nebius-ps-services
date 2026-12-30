> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/13_h100_preflight.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-13-build-and-identify-the-h100-cuda-execution-target"></a>

# 实验 13：构建并识别 H100 CUDA 执行目标

自定义内核依赖必须相互匹配的编译器、目标架构、运行时和物理设备。本实验在任何优化实验之前建立必要的 H100/SM90 执行目标。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/13_h100_preflight.sbatch --workload small

# Optional profiling
sbatch slurm/13_h100_preflight.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/13_h100_preflight/jobs/<JOB_ID>/result.json
```

可复现的内核工作始于明确的工具链与执行目标。

