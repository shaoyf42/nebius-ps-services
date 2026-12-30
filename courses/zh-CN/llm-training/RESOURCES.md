> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/RESOURCES.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="official-resources"></a>

# 官方资源

1. [PyTorch 初学者教程：优化模型参数](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html)
2. [PyTorch 初学者教程：自动微分](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)
3. [Transformer Engine NVFP4 与随机舍入：Blackwell 对比，而非 H100 实验](https://nvidia.github.io/TransformerEngine/features/low_precision_training/nvfp4/nvfp4.html)

4. [PyTorch 交叉熵损失、logits 和忽略标签](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html)
5. [PyTorch 自动混合精度](https://docs.pytorch.org/docs/stable/amp.html)
6. [PyTorch 分布式概览](https://docs.pytorch.org/tutorials/beginner/dist_overview.html)
7. [PyTorch DistributedDataParallel 梯度语义](https://docs.pytorch.org/docs/stable/generated/torch.nn.parallel.DistributedDataParallel.html)
8. [Hugging Face 无填充训练和样本边界](https://huggingface.co/docs/transformers/main/padding_free)
9. [PyTorch FSDP2 教程](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html)
10. [PyTorch 激活值检查点](https://docs.pytorch.org/docs/stable/checkpoint.html)
11. [NVIDIA Transformer Engine](https://docs.nvidia.com/deeplearning/transformer-engine/)
12. [Transformer Engine PyTorch API](https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/api/pytorch.html)
13. [Transformer Engine 低精度训练简介](https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/features/low_precision_training/introduction/introduction.html)
14. [Transformer Engine FP8 配方](https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/api/common.html)
15. [Megatron Core 并行指南](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/parallelism-guide.html)
16. [Megatron Core 分布式优化器](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/features/dist_optimizer.html)
17. [Megatron Core 混合专家指南](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/features/moe.html)
18. [NVIDIA CUTLASS 分组 GEMM 调度](https://docs.nvidia.com/cutlass/latest/media/docs/cpp/grouped_scheduler.html)
19. [Hugging Face PEFT LoRA](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora)
20. [Hugging Face TRL GRPO Trainer](https://huggingface.co/docs/trl/main/en/grpo_trainer)
21. [Slurm sbatch](https://slurm.schedmd.com/sbatch.html)

<a name="transfer-and-retention-mechanisms"></a>

## 传输与保留机制

1. [DDP 通信 hook 与 PowerSGD 状态](https://docs.pytorch.org/docs/2.14/ddp_comm_hooks.html)
2. [DDP 梯度桶大小和 hook 契约](https://docs.pytorch.org/docs/2.14/generated/torch.nn.parallel.DistributedDataParallel.html)
3. [NVIDIA Megatron 激活值重计算：完整和选择性粒度](https://docs.nvidia.com/nemo/megatron-bridge/latest/training/activation-recomputation.html)
4. [CUDA Graph：显式构造与流捕获](https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/cuda-graphs.html)

<a name="advanced-gpu-fabric-experiments"></a>

## 高级 GPU 高速互连实验

1. [Nebius GPU 平台和预设](https://docs.nebius.com/compute/virtual-machines/types) — 匹配选定的八 GPU H100 预设及受支持的 GPU 集群。
2. [NVIDIA nvbandwidth，经过审查的源码](https://github.com/NVIDIA/nvbandwidth/tree/82fc4e8c6afa0babb8687793678f615b3b8d793e) — 单节点定向点对点流量和验证。
3. [RDMA perftest，经过审查的源码](https://github.com/linux-rdma/perftest/tree/b513a77278c8061ca6c4dcd1a95d08801c6e7623) — 经过验证的主机/CUDA 缓冲区及队列深度实验。
4. [GPUDirect RDMA](https://docs.nvidia.com/cuda/gpudirect-rdma/) — 注册及平台先修条件。
5. [PyTorch 性能分析器配方](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) — 按计划采集 CPU/CUDA 追踪、形状及内存。
6. [Nsight Systems 用户指南](https://docs.nvidia.com/nsight-systems/UserGuide/index.html) — 分布式进程捕获及 NCCL 时间线。

