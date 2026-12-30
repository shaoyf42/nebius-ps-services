> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/28_continuous_batching.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-28-compare-full-prefill-and-chunked-scheduling"></a>

# 实验 28：比较完整 Prefill 和分块调度

长提示词处理可能延迟已准备生成另一个 token 的请求。本实验对固定到达情况下完整的非抢占 Prefill 和有界 Prefill 分块如何影响接纳机会进行建模。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/28_continuous_batching.sbatch --workload small

# Optional profiling
sbatch slurm/28_continuous_batching.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/28_continuous_batching/jobs/<JOB_ID>/result.json
```

调度同时改变等待的对象与总体进展。

