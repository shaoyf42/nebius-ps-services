> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/RESOURCES.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="official-resources"></a>

# 官方资源

1. [NVIDIA 对 LLM 推理、Prefill 和 Decode 的解释](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/)
2. [SGLang 作者：RadixAttention 和前缀树 KV 复用](https://www.lmsys.org/blog/2024-01-17-sglang/)
3. [TensorRT-LLM 推测解码系列与支持边界](https://nvidia.github.io/TensorRT-LLM/features/speculative-decoding.html)
4. [NVIDIA Model Optimizer：Medusa 头与 EAGLE 特征草稿](https://nvidia.github.io/Model-Optimizer/guides/5_speculative_decoding.html)
5. [NVIDIA AIPerf 与 GenAI-Perf 功能比较](https://docs.nvidia.com/aiperf/getting-started/gen-ai-perf-vs-ai-perf-cli-feature-comparison-matrix)

6. [PyTorch 缩放点积注意力](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html)
7. [PyTorch 向量范数：用于汇总张量误差计算](https://docs.pytorch.org/docs/2.14/generated/torch.linalg.vector_norm.html)
8. [PyTorch 分布式张量集合通信：broadcast、AllGather 和 AllReduce](https://docs.pytorch.org/docs/2.14/distributed.html)
9. [Hugging Face 生成策略](https://huggingface.co/docs/transformers/main/en/generation_strategies)
10. [vLLM 文档](https://docs.vllm.ai/en/v0.28.0/)
11. [vLLM 0.28 服务选项](https://docs.vllm.ai/en/v0.28.0/cli/serve/)
12. [vLLM 0.28 推测解码配置](https://docs.vllm.ai/en/v0.28.0/api/vllm/config/speculative/)
13. [TensorRT-LLM 文档](https://nvidia.github.io/TensorRT-LLM/latest/index.html)
14. [NVIDIA TensorRT-LLM Triton 后端](https://github.com/triton-inference-server/tensorrtllm_backend)
15. [TensorRT-LLM 性能调优](https://nvidia.github.io/TensorRT-LLM/performance/performance-tuning-guide/index.html)
16. [TensorRT-LLM 量化和 NVIDIA Model Optimizer](https://nvidia.github.io/TensorRT-LLM/latest/features/quantization.html)
17. [TensorRT-LLM MHA、MQA、GQA 和 XQA](https://nvidia.github.io/TensorRT-LLM/features/attention.html)
18. [Triton TensorRT-LLM 后端](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/tensorrtllm_backend/README.html)
19. [NVIDIA AIPerf 概览](https://docs.nvidia.com/nim/benchmarking/llm/latest/overview.html)
20. [NVIDIA AIPerf 指标](https://docs.nvidia.com/nim/benchmarking/llm/latest/metrics.html)
21. [AIPerf token、数据块及完成指标定义](https://docs.nvidia.com/aiperf/reference/ai-perf-metrics-reference)
22. [NVIDIA AIPerf 命令行选项](https://docs.nvidia.com/aiperf/reference/command-line-options)
23. [vLLM 并行配置](https://docs.vllm.ai/en/v0.28.0/api/vllm/config/parallel/)
24. [NVIDIA Dynamo 分离式服务](https://docs.nvidia.com/dynamo/components/router/disaggregated-serving)
25. [NVIDIA 对 Prefill、首 token 生成及后续 Decode 的解释](https://developer.nvidia.com/blog/?p=95274)
26. [NVIDIA Dynamo KV 感知路由](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/kv-aware-routing)
27. [NVIDIA Dynamo RDMA 概览及所需平台支持](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/rdma-setup/overview)
28. [Slurm sbatch](https://slurm.schedmd.com/sbatch.html)

<a name="transfer-and-retention-mechanisms"></a>

## 传输与保留机制

1. [GPUDirect Storage 设计及控制/数据路径](https://docs.nvidia.com/gpudirect-storage/design-guide/index.html)
2. [GPUDirect Storage 直连和兼容路径](https://docs.nvidia.com/gpudirect-storage/o-direct-guide/)
3. [Dynamo KV Cache 卸载层级](https://docs.nvidia.com/dynamo/latest/kubernetes/kv-cache-offloading/overview)
4. [精确推测采样及恢复（原始论文）](https://arxiv.org/abs/2211.17192)
5. [FlashAttention：分块注意力与在线归一化（原始论文）](https://arxiv.org/abs/2205.14135)
6. [TensorRT-LLM 上下文/生成阶段与 in-flight batching](https://nvidia.github.io/TensorRT-LLM/advanced/gpt-attention.html)
7. [NVIDIA Model Optimizer 量化与导出](https://nvidia.github.io/Model-Optimizer/guides/1_quantization.html)
8. [CUDA Graphs：显式构建与流捕获](https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/cuda-graphs.html)
9. [vLLM 抢占及请求恢复](https://docs.vllm.ai/en/latest/configuration/optimization/)
10. [Transformers 自定义模型加载与远程代码注意事项](https://huggingface.co/docs/transformers/models#custom-models)

<a name="advanced-gpu-fabric-experiments"></a>

## 高级 GPU 互连实验

1. [Nebius GPU 平台与预设](https://docs.nebius.com/compute/virtual-machines/types) — 匹配所选每节点 8 张 GPU 的 H100 预设及受支持 GPU 集群。
2. [NVIDIA nvbandwidth，已审查的源码](https://github.com/NVIDIA/nvbandwidth/tree/82fc4e8c6afa0babb8687793678f615b3b8d793e) — 单节点定向对等流量与验证。
3. [RDMA perftest，已审查的源码](https://github.com/linux-rdma/perftest/tree/b513a77278c8061ca6c4dcd1a95d08801c6e7623) — 经验证的主机/CUDA 缓冲区和队列深度实验。
4. [GPUDirect RDMA](https://docs.nvidia.com/cuda/gpudirect-rdma/) — 注册与平台先修要求。
5. [PyTorch 性能剖析器方案](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) — 按计划采集 CPU/CUDA 跟踪、形状和内存。
6. [Nsight Systems 用户指南](https://docs.nvidia.com/nsight-systems/UserGuide/index.html) — 分布式进程捕获与 NCCL 时间线。

