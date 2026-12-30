> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/03_tiled_transpose.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-03-coalesce-a-transpose-and-reduce-shared-memory-conflicts"></a>

# 实验 03：合并转置访问并减少共享内存冲突

直接实现转置时，读取或写入必然有一侧采用跨步访问。本实验比较朴素、分块未填充、分块已填充的 CUDA 转置。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/03_tiled_transpose.sbatch --workload small

# Optional profiling
sbatch slurm/03_tiled_transpose.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/03_tiled_transpose/jobs/<JOB_ID>/result.json
```

分块协调全局访问与局部复用；填充改变存储体布局。

