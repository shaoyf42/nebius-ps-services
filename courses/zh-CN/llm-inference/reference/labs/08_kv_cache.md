> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/08_kv_cache.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-08-compare-cached-attention-with-full-recomputation"></a>

# 实验 08：比较缓存注意力与完整重计算

自回归生成反复需要先前位置的键和值。KV Cache 保留这些张量，使每个新步骤可以复用它们，而无需重新计算整个前缀。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/08_kv_cache.sbatch --workload small

# Optional profiling
sbatch slurm/08_kv_cache.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/08_kv_cache/jobs/<JOB_ID>/result.json
```

缓存以持久化状态和不断增长的读取量换取重复计算的减少。

