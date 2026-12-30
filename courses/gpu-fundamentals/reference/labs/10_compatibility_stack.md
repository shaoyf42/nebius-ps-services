> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/labs/10_compatibility_stack.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-10-identify-the-software-layer-behind-gpu-execution"></a>

# 实验 10：识别 GPU 执行背后的软件层

驱动、CUDA 运行时、编译工具包和 PyTorch 的版本回答不同的问题。本实验分别记录这些版本，并在 H100 上启动一个小型框架操作。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/10_compatibility_stack.sbatch --workload small

# Optional profiling
sbatch slurm/10_compatibility_stack.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/10_compatibility_stack/jobs/<JOB_ID>/result.json
```

兼容性是层间关系，而不是单一版本标签。

