> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/20_d2h_pipeline.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-20-drain-a-bounded-d2h-output-pipeline"></a>

# 实验 20：排空有界 D2H 输出流水线

GPU 可能已完成输出生产，而拷贝或 CPU 消费者仍占有其数据。本实验构建缺失的完成路径。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/20_d2h_pipeline.sbatch --mode serial --slots 2 --workers 2 --sink-ms 2 --workload small

# Optional profiling
sbatch slurm/20_d2h_pipeline.sbatch --mode serial --slots 2 --workers 2 --sink-ms 2 --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/20_d2h_pipeline/jobs/<JOB_ID>/result.json
```

只有全部必要输出都被消费，所测操作才结束。

