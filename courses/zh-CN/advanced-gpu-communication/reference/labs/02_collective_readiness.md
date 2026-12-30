> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/02_collective_readiness.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-02-verify-the-two-node-h100-platform"></a>

# 实验 02：验证双节点 H100 平台

在解释 GPU 耗时之前，先确认程序实际运行在预期的平台上。本实验在两台各配备八块 GPU 的工作节点上各使用一个 rank，检查进程布置、设备可见性和通信。对于基础课作业，请阅读至第 12 课并完成通用准备及互连验证；优化课、专项课程、实验 01 和实验 03–07 均不是前置条件。所提供的启动器仍会检查 16 块 H100 的互连结构。继续实验 08 前，须验证本实验的布置及正确性结果。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/02_collective_readiness.sbatch --workload small

# Optional profiling
sbatch slurm/02_collective_readiness.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/02_collective_readiness/jobs/<JOB_ID>/result.json
```

现在你已明确执行拓扑，后续集合通信实验可以在此基础上进行。

