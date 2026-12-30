> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/07_profile_workload.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-07-build-a-readable-profiler-map-of-a-workload"></a>

# 实验 07：构建工作负载的可读性能分析地图

有用的性能分析将应用区域与 GPU 活动联系起来，让你能够解释延迟，而不只是采集大型报告。本实验在小型张量工作负载周围提供有标签的 PyTorch 与 NVTX 范围。正常执行使用内置 PyTorch 采集器；外部捕获会禁用它。

<a name="diagram"></a>

## 图示

![通过 NVTX 进行框架到内核的归因](../../../../gpu-optimizations/reference/diagrams/framework-to-kernel-attribution-with-nvtx.svg)

![Nsight Systems 中同步和启动修复的证据](../../../../gpu-optimizations/reference/diagrams/nsight-systems-evidence-for-synchronization-and-launch-fixes.svg)

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/07_profile_workload.sbatch --workload small --export-trace

# Optional profiling
sbatch slurm/07_profile_workload.sbatch --workload small --export-trace --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/07_profile_workload/jobs/<JOB_ID>/result.json
```

范围定义得当可使性能分析结果易于解释。

