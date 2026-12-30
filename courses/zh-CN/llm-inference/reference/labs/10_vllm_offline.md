> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/10_vllm_offline.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-10-measure-batched-offline-generation-with-vllm"></a>

# 实验 10：使用 vLLM 度量组批离线生成

离线推理将已知的一组提示词提交给引擎，不对外提供 HTTP 服务。本实验在准备好的原生运行时中执行真实的 vLLM 生成，并统计所有实测请求及输出 token。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/10_vllm_offline.sbatch --workload small

# Optional profiling
sbatch slurm/10_vllm_offline.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/10_vllm_offline/jobs/<JOB_ID>/result.json
```

离线吞吐量要求完整的工作量统计和固定生成语义。

