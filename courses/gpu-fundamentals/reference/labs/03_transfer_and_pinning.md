> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/reference/labs/03_transfer_and_pinning.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-03-measure-pageable-and-pinned-host-transfers"></a>

# 实验 03：测量可分页和固定主机内存的传输

固定内存可帮助 GPU 直接传输数据，但分配固定缓冲区并请求非阻塞复制，不会自动实现传输与计算重叠。本实验使用包括等待每次复制完成时间的 CPU 计时器，测量四种主机到设备的复制组合。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/03_transfer_and_pinning.sbatch --workload small

# Optional profiling
sbatch slurm/03_transfer_and_pinning.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/03_transfer_and_pinning/jobs/<JOB_ID>/result.json
```

页锁定是使能机制，并非重叠保证。

