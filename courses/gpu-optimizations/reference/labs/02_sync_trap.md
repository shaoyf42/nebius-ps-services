> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/02_sync_trap.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-02-remove-unnecessary-per-step-host-synchronization"></a>

# 实验 02：移除不必要的逐步主机同步

将 CUDA 标量获取至 Python 可能迫使主机等待 GPU。在重复循环中，这些等待可能阻止后续工作的高效提交。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/02_sync_trap.sbatch --workload small

# Optional profiling
sbatch slurm/02_sync_trap.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/02_sync_trap/jobs/<JOB_ID>/result.json
```

批量处理观测可以在不改变数学工作负载的情况下改善执行，但会改变信息可用的时刻。

