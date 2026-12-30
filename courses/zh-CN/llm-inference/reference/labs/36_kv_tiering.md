> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/36_kv_tiering.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-36-model-kv-retention-and-restore-decisions"></a>

# 实验 36：对 KV 保留和恢复决策建模

只有兼容缓存状态能够保留到下一个请求到来，而且恢复值得其成本，可复用前缀才有价值。本 CPU 实验明确对这些决策建模。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/36_kv_tiering.sbatch --host-prefixes 0 --storage-prefixes 0 --workload small

# Optional profiling
sbatch slurm/36_kv_tiering.sbatch --host-prefixes 0 --storage-prefixes 0 --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/36_kv_tiering/jobs/<JOB_ID>/result.json
```

有用的缓存策略平衡有效复用、容量、传输和写入成本。

