> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/13_collective_overlap.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-13-test-whether-communication-can-overlap-independent-compute"></a>

# 实验 13：检验通信能否与独立计算重叠

API 是异步的，并不意味着通信一定会被隐藏。本实验在两个 H100 节点间，比较串行执行计算与 AllReduce 的方案，以及允许两个独立任务重叠的调度方案。

<a name="diagram"></a>

## 示意图

![双节点工作串行与重叠对比](../../../../advanced-gpu-communication/reference/diagrams/13_collective_overlap-serialized-versus-overlapped-two-node-work.svg)

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/13_collective_overlap.sbatch --workload small

# Optional profiling
sbatch slurm/13_collective_overlap.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/13_collective_overlap/jobs/<JOB_ID>/result.json
```

重叠需要任务独立、及时提交、资源可用，以及真实包含两项任务均完成的计时边界。

