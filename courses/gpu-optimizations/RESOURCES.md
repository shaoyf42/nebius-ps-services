> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/RESOURCES.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="official-resources"></a>

# 官方资源

1. [CUDA 编程模型与 CPU/GPU 职责](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html)

2. [PyTorch 性能调优指南](https://docs.pytorch.org/tutorials/recipes/recipes/tuning_guide.html)
3. [使用 Tensor.item 提取 PyTorch 标量](https://docs.pytorch.org/docs/2.14/generated/torch.Tensor.item.html)
4. [PyTorch Profiler](https://docs.pytorch.org/docs/stable/profiler.html)
5. [torch.compile](https://docs.pytorch.org/docs/stable/generated/torch.compile.html)
6. [PyTorch CUDA Graph](https://docs.pytorch.org/docs/stable/notes/cuda.html#cuda-graphs)
7. [NVIDIA CUDA Graph：节点、依赖、捕获、实例化和更新](https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/cuda-graphs.html)
8. [NVIDIA Nsight Systems](https://docs.nvidia.com/nsight-systems/UserGuide/index.html)
9. [NVIDIA Nsight Compute 性能分析指南](https://docs.nvidia.com/nsight-compute/ProfilingGuide/)
10. [CUDA C++ 最佳实践指南](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/)
11. [CUDA Runtime 事件计时](https://docs.nvidia.com/cuda/cuda-runtime-api/group__CUDART__EVENT.html)
12. [NVIDIA DALI 用户指南](https://docs.nvidia.com/deeplearning/dali/user-guide/docs/)
13. [CUDA Runtime 内存池 API](https://docs.nvidia.com/cuda/cuda-runtime-api/group__CUDART__MEMORY__POOLS.html)
14. [NCCL 文档](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/)
15. [Slurm sbatch](https://slurm.schedmd.com/sbatch.html)
16. [NCCL 概述及受支持通信路径](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/overview.html)
17. [NVIDIA DGX H100 系统与网络拓扑](https://docs.nvidia.com/dgx/dgxh100-user-guide/introduction-to-dgxh100.html)
18. [NVIDIA RDMA 架构、注册及工作队列](https://docs.nvidia.com/rdma-aware-networks-programming-user-manual-1-7.pdf)
19. [NVIDIA DGX SuperPOD H100 计算与管理互连网络](https://docs.nvidia.com/dgx-superpod/reference-architecture-scalable-infrastructure-h100/latest/network-fabrics.html)
20. [NCCL GPU 到 NIC 注册与拓扑故障排查](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/gpu_troubleshooting.html)
21. [NCCL 网络诊断及 RoCE GID 指南](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/networking_troubleshooting.html)
22. [NCCL 环境变量定义与警告](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/env.html)
23. [NCCL 性能分诊与调优](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/performance_and_tuning.html)
24. [NVIDIA NCCL Tests v2.20.0 构建与 CLI](https://github.com/NVIDIA/nccl-tests/blob/v2.20.0/README.md)
25. [NCCL Tests 集合通信带宽公式](https://github.com/NVIDIA/nccl-tests/blob/v2.20.0/doc/PERFORMANCE.md)
26. [NCCL Tests v2.20.0 表格写入及环境导出行为](https://github.com/NVIDIA/nccl-tests/blob/v2.20.0/src/util.cu)
27. [NCCL Tests 计时与设备映射实现](https://github.com/NVIDIA/nccl-tests/blob/v2.20.0/src/common.cu)
28. [Slurm MPI 集成指南](https://slurm.schedmd.com/mpi_guide.html)

<a name="transfer-and-retention-mechanisms"></a>

## 传输与保留机制

1. [CUDA 异步执行](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/asynchronous-execution.html)
2. [CUDA 页锁定内存及重叠传输](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html)
3. [PyTorch 页锁定与非阻塞传输安全](https://docs.pytorch.org/tutorials/intermediate/pinmem_nonblock.html)
4. [使用 CPU 计时器与 CUDA 事件进行 CUDA 计时](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/#timing)
5. [PyTorch 编译器图断裂](https://docs.pytorch.org/docs/stable/compile/programming_model.graph_breaks_index.html)

<a name="advanced-gpu-fabric-experiments"></a>

## 高级 GPU 互连实验

1. [Nebius GPU 平台与预设](https://docs.nebius.com/compute/virtual-machines/types) — 匹配选定的八 GPU H100 预设及受支持 GPU 集群。
2. [NVIDIA nvbandwidth，已审查源码](https://github.com/NVIDIA/nvbandwidth/tree/82fc4e8c6afa0babb8687793678f615b3b8d793e) — 单节点有方向的对等流量与验证。
3. [RDMA perftest，已审查源码](https://github.com/linux-rdma/perftest/tree/b513a77278c8061ca6c4dcd1a95d08801c6e7623) — 已验证的主机/CUDA 缓冲区与队列深度实验。
4. [GPUDirect RDMA](https://docs.nvidia.com/cuda/gpudirect-rdma/) — 注册与平台先决条件。
5. [PyTorch Profiler 实践](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) — 按计划捕获的 CPU/CUDA 追踪、形状与内存。
6. [Nsight Systems 用户指南](https://docs.nvidia.com/nsight-systems/UserGuide/index.html) — 分布式进程捕获及 NCCL 时间线。

