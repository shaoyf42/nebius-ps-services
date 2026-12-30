> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/15_streaming_client.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-15-observe-first-content-and-streaming-gaps"></a>

# 实验 15：观察首个内容与流式传输间隔

用户体验到的流式生成是先等待首个内容，然后陆续收到内容。本实验记录来自回环服务的这些客户端事件。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/15_streaming_client.sbatch --workload small

# Optional profiling
sbatch slurm/15_streaming_client.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/15_streaming_client/jobs/<JOB_ID>/result.json
```

测量客户端实际观测到的内容，并准确命名这些指标。

