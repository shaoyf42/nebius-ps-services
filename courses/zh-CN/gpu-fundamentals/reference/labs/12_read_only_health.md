> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/labs/12_read_only_health.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-12-read-gpu-health-and-sharing-signals-safely"></a>

# 实验 12：安全读取 GPU 健康与共享信号

慢速结果可能与值得调查的温度、功率、错误或共享状况同时出现。本实验采集范围受限的只读快照，并说明无法从中推断什么。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/12_read_only_health.sbatch --workload small

# Optional profiling
sbatch slurm/12_read_only_health.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/12_read_only_health/jobs/<JOB_ID>/result.json
```

运维证据有助于验证测量条件，但本身不能建立因果关系。

