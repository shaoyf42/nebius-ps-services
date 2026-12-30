> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/33_speculative_engine_client.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-33-check-greedy-equivalence-in-a-speculative-engine-campaign"></a>

# 实验 33：在推测解码引擎测试活动中检查贪心等效性

接受吞吐量对比之前，真实引擎推测解码必须保持预期的目标输出。此可选实验向一个引擎方案发送固定的贪心工作负载，并记录私有的响应摘要。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/33_speculative_engine_client.sbatch --workload small

# Optional profiling
sbatch slurm/33_speculative_engine_client.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/33_speculative_engine_client/jobs/<JOB_ID>/result.json
```

推测解码加速取决于工作负载、接受情况及开销。

