> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/30_engine_profile.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-30-probe-an-engines-readiness-and-request-schema"></a>

# 实验 30：探测引擎的就绪状态和请求模式

不同推理服务器即使托管相似的模型，也会暴露不同的就绪端点和请求模式。本实验通过兼容 OpenAI 的 API 或所声明的 TensorRT-LLM/Triton 仓库配置发送一个有界请求。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/30_engine_profile.sbatch Qwen/Qwen2.5-0.5B-Instruct 7ae557604adf67be50417f59c2c2f167def9a775 --workload small

# Optional profiling
sbatch slurm/30_engine_profile.sbatch Qwen/Qwen2.5-0.5B-Instruct 7ae557604adf67be50417f59c2c2f167def9a775 --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/30_engine_profile/jobs/<JOB_ID>/result.json
```

基准测试之前验证准确的协议与制品。

