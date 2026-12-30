> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/labs/08_operator_to_kernels.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-08-map-pytorch-operations-to-gpu-activity"></a>

# 实验 08：将 PyTorch 操作映射到 GPU 活动

一行张量代码可触发多个框架操作和许多 GPU 内核。本实验分析一条小型投影、归一化和激活链，以便将高层意图与执行成本关联起来。正常执行使用 PyTorch 内置采集器；外部捕获会禁用它。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/08_operator_to_kernels.sbatch --workload small

# Optional profiling
sbatch slurm/08_operator_to_kernels.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/08_operator_to_kernels/jobs/<JOB_ID>/result.json
```

算子名称提供初步映射，而非一对一的内核标识。

