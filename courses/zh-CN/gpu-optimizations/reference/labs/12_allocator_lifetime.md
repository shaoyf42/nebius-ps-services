> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/12_allocator_lifetime.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-12-follow-live-cached-and-released-gpu-memory"></a>

# 实验 12：跟踪存活、缓存与释放的 GPU 内存

删除张量不一定将其保留内存归还驱动，而清空缓存也无法释放存活张量。本实验通过简短分配生命周期使这些区别可观察。

<a name="diagram"></a>

## 图示

![CUDA 分配器生命周期与碎片化](../../../../gpu-optimizations/reference/diagrams/cuda-allocator-lifetime-and-fragmentation.svg)

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/12_allocator_lifetime.sbatch --workload small

# Optional profiling
sbatch slurm/12_allocator_lifetime.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/12_allocator_lifetime/jobs/<JOB_ID>/result.json
```

诊断内存问题之前，区分所有权与保留。

