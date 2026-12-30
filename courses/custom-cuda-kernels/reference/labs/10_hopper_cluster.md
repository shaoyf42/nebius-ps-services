> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/10_hopper_cluster.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-10-qualify-an-optional-thread-block-cluster-launch"></a>

# 实验 10：验证可选的线程块集群启动

Hopper 线程块集群在独立线程块之外引入额外的执行分组。本可选实验检查声明的集群启动能否运行并产生预期线程块 ID。共享准备过程提供其独立 SM90a 构建；这个 GPU 作业验证可选执行路径。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/10_hopper_cluster.sbatch --workload small

# Optional profiling
sbatch slurm/10_hopper_cluster.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/10_hopper_cluster/jobs/<JOB_ID>/result.json
```

进阶硬件特性需要单独限定范围的激活与正确性证据。

