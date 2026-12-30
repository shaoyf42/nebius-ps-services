> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/14_distributed_profiling.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-14-correlate-pytorch-and-systems-traces-across-ranks"></a>

# 实验 14：关联各 rank 的 PyTorch 与 Systems 跟踪记录

独立计算可以与异步 AllReduce 重叠，直到某个依赖该结果的消费者需要该结果为止。在本实验中，你将测量基线、检查证据，并在保持有效工作量不变的情况下改变一个控制项。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/14_distributed_profiling.sbatch --workload small --overlap off

# Optional profiling
sbatch slurm/14_distributed_profiling.sbatch --workload small --overlap off --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/14_distributed_profiling/jobs/<JOB_ID>/result.json
```

利用跟踪记录定位通信相对于计算的位置；诊断过程中的耗时不能作为无干扰的基准测试证据。

