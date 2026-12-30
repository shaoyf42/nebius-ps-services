> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/27_paged_kv.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-27-follow-paged-cache-allocation-growth-and-recycling"></a>

# 实验 27：跟踪分页缓存分配、增长与循环利用

分页 KV 存储为每个请求提供一个指向物理缓存页的逻辑块表。本实验在确定性的 Python 模型中实现此所有权生命周期，包括增长失败和页复用。

<a name="diagram"></a>

## 示意图

![释放前及复用后的分页 KV 块](../../../../llm-inference/reference/diagrams/paged-kv-blocks-before-release-and-after-reuse.svg)

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/27_paged_kv.sbatch --workload small --block-tokens 16 --total-blocks 4

# Optional profiling
sbatch slurm/27_paged_kv.sbatch --workload small --block-tokens 16 --total-blocks 4 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/27_paged_kv/jobs/<JOB_ID>/result.json
```

正确的分页既需要生命周期不变量，也需要容量计算。

