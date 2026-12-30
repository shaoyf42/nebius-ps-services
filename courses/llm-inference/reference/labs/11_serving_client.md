> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/11_serving_client.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-11-measure-concurrent-completion-requests"></a>

# 实验 11：度量并发补全请求

服务系统的性能包括请求处理和补全结果交付，而非仅 GPU 算子内核。本实验向本地兼容 OpenAI 的端点发送有界的并发请求，并度量整个客户端测试活动。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/11_serving_client.sbatch --workload small

# Optional profiling
sbatch slurm/11_serving_client.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/11_serving_client/jobs/<JOB_ID>/result.json
```

客户端度量要求明确到达/负载与输出语义。

