> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/11_collective_layout.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-11-compare-flat-and-hierarchical-all-reduce"></a>

# 实验 11：比较扁平式与分层式 AllReduce

AllReduce 将求和结果返回给每个参与者。在本实验中，你将测量基线、检查证据，并在保持有效工作量不变的情况下改变一个控制项。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/11_collective_layout.sbatch --workload small --layout flat

# Optional profiling
sbatch slurm/11_collective_layout.sbatch --workload small --layout flat --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/11_collective_layout/jobs/<JOB_ID>/result.json
```

只有在分布式正确性检查通过后，再读取报告的扁平式或分层式集合通信耗时。

