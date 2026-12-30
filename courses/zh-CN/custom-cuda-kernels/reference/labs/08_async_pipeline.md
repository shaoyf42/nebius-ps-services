> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/08_async_pipeline.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-08-double-buffer-global-to-shared-copies"></a>

# 实验 08：对全局内存到共享内存复制使用双缓冲

异步复制可以在处理当前分块时准备下一个分块，但正确暂存及足够的独立计算至关重要。本实验比较串行分块变换与双缓冲 Cooperative Groups 复制流水线。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/08_async_pipeline.sbatch --workload small

# Optional profiling
sbatch slurm/08_async_pipeline.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/08_async_pipeline/jobs/<JOB_ID>/result.json
```

流水线需要明确的生产者/消费者契约。

