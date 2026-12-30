> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/23_speculative_decoding.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-23-trace-speculative-acceptance-rejection-and-recovery"></a>

# 实验 23：跟踪推测接受、拒绝和恢复

推测解码通过成本较低的草稿机制提出多个 token，并让目标模型进行验证。本实验使用一个小型合成贪心目标模型，使接受及恢复过程清晰可见。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/23_speculative_decoding.sbatch --workload small --draft-length 4 --max-new-tokens 32

# Optional profiling
sbatch slurm/23_speculative_decoding.sbatch --workload small --draft-length 4 --max-new-tokens 32 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/23_speculative_decoding/jobs/<JOB_ID>/result.json
```

接受是机制，而非加速保证。

