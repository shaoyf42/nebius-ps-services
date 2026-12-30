> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/20_prefix_cache_client.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-20-investigate-reusable-prompt-prefixes-in-a-live-engine"></a>

# 实验 20：研究运行中引擎可复用的提示词前缀

重复提示词前缀可以复用已计算的 KV 状态，但仅有可见文本重复不能证明缓存命中。本实验针对本地引擎比较重复前缀与独有前缀的请求组。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/20_prefix_cache_client.sbatch --workload small

# Optional profiling
sbatch slurm/20_prefix_cache_client.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/20_prefix_cache_client/jobs/<JOB_ID>/result.json
```

缓存结论需要同时具有身份、工作负载和引擎证据。

