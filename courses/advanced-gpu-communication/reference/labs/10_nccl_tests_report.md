> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/10_nccl_tests_report.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-10-run-and-interpret-nvidia-nccl-tests-on-slurm"></a>

# 实验 10：在 Slurm 上运行并解读 NVIDIA NCCL Tests

NVIDIA NCCL Tests 将集合通信性能与模型计算分离。在本实验中，你将在两个 H100 节点上启动其 AllReduce 基准测试，检查 rank 与版本记录，解读两种缓冲区放置方式的结果，并比较基线与一个有依据的候选方案。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/10_nccl_tests_report.sbatch default --workload small

# Optional profiling
sbatch slurm/10_nccl_tests_report.sbatch default --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/10_nccl_tests_report/jobs/<JOB_ID>/result.json
```

可信的基准测试报告需要明确运行身份、正确的 rank 布置、已验证输出、定义清晰的单位及独立的重复测量。

