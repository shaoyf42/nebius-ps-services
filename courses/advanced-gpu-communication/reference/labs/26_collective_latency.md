> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/26_collective_latency.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-26-separate-collective-latency-from-payload-throughput"></a>

# 实验 26：区分集合通信延迟与有效载荷吞吐量

AllReduce 汇总各 rank 的值，并将结果返回每个参与者。对于四字节有效载荷，启动、协议与同步开销占主导。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/26_collective_latency.sbatch --workload small --algorithm auto

# Optional profiling
sbatch slurm/26_collective_latency.sbatch --workload small --algorithm auto --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/26_collective_latency/jobs/<JOB_ID>/result.json
```

说明改变了什么、哪项观察支持该机制，以及还有哪种替代解释尚未排除。

