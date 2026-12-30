> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/31_context_parallel.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-31-place-hierarchical-context-parallel-communication"></a>

# 实验 31：布置分层上下文并行通信

上下文并行将长 token 序列切分到多个 rank，同时保留对完整上下文的注意力计算。分层上下文并行在节点内部和节点之间使用不同的通信方式。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/31_context_parallel.sbatch --workload small --layout flat --reference "$CONTEXT_REFERENCE"

# Optional profiling
sbatch slurm/31_context_parallel.sbatch --workload small --layout flat --reference "$CONTEXT_REFERENCE" --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/31_context_parallel/jobs/<JOB_ID>/result.json
```

说明改变了什么、哪项观察支持该机制，以及还有哪种替代解释尚未排除。

