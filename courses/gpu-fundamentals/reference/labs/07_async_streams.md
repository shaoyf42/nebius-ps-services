> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/labs/07_async_streams.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-07-separate-submission-time-from-device-completion"></a>

# 实验 07：区分提交时间与设备完成时间

GPU 工作通常异步入队，因此短暂的 Python 调用并不表示 GPU 操作耗时短。本实验对比矩阵工作中的主机提交时间、串行设备执行和独立流执行。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/07_async_streams.sbatch --workload small

# Optional profiling
sbatch slurm/07_async_streams.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/07_async_streams/jobs/<JOB_ID>/result.json
```

流用于表达独立工作，并不会凭空增加硬件容量。

