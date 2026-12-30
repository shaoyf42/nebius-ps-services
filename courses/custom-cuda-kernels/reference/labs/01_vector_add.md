> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/01_vector_add.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-01-launch-and-validate-a-bounds-safe-vector-kernel"></a>

# 实验 01：启动并验证具有边界安全性的向量内核

向量加法足够简单，可以在不被算法掩盖的情况下展示 CUDA 程序的基本结构。本实验分配设备缓冲区、传输输入、启动一维内核，并将每个输出与 CPU 参考实现比较。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/01_vector_add.sbatch --workload small

# Optional profiling
sbatch slurm/01_vector_add.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/01_vector_add/jobs/<JOB_ID>/result.json
```

正确的索引、所有权和检查应先于调优。

