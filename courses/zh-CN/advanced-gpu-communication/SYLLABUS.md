> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/SYLLABUS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-route"></a>

# 实验路线

实践前请阅读 [GPU 性能工具](../gpu-performance-tools/COURSE.md) 课程。遵循[实验准备](../lab-guide.md#lab-preparation)，并在开始实验路线前阅读单条设置命令的完成摘要。在文件名、仪表盘和证据中保留这些身份信息。机制实验特意预留整个互连资源，同时仅使用其模型所需的 rank。

如需复习张量解读，请使用[面向 GPU 性能工程的 PyTorch](../pytorch-gpu-performance-engineering/COURSE.md)，这是一门简洁的可视化课程，提供带注释的示例，无实验。

对于下文完整实验路线，请完成基础课、优化课和相关训练或推理基础课程，或具备等效能力：启动 Slurm 作业、在不开启性能分析的情况下获得正确结果并解读 GPU 时间线。从实验 01 开始。对于基础课第 12 课，阅读至该课便能从实验 02 开始，验证其布置及正确性，再运行实验 08 并返回基础课。完成该作业无需优化课、专项课程、实验 01 和实验 03–07。两个入口均要求完成通用准备，并使用通过验证的两台工作节点、16 块 H100 互连环境。

<a name="qualify-placement-and-fabric"></a>

## 验证布置与互连

- [实验 01：验证 GPU 互连结构和 rank 布置](reference/labs/01_fabric_topology.md)
- [实验 02：验证双节点 H100 平台](reference/labs/02_collective_readiness.md)
- [实验 03：验证分布式训练资源分配](reference/labs/03_training_readiness.md)
- [实验 04：验证双节点推理机制平台](reference/labs/04_inference_readiness.md)
- [实验 05：建立优化平台的约束条件](reference/labs/05_transport_readiness.md)
- [实验 06：比较复制引擎和 SM 的对等通信流量](reference/labs/06_nvlink_bandwidth.md)
- [实验 07：验证 InfiniBand 上的主机与 GPU 内存](reference/labs/07_rdma_bandwidth.md)


<a name="understand-collectives-and-rank-timelines"></a>

## 理解集合通信与 rank 时间线

- [实验 08：测量双节点 NCCL AllReduce](reference/labs/08_distributed_collectives.md)
- [实验 09：测量双节点 NCCL 的消息大小性能曲线](reference/labs/09_nccl_transport_sweep.md)
- [实验 10：在 Slurm 上运行并解读 NVIDIA NCCL Tests](reference/labs/10_nccl_tests_report.md)
- [实验 11：比较扁平式与分层式 AllReduce](reference/labs/11_collective_layout.md)
- [实验 12：比较单 GPU 与双节点 DDP](reference/labs/12_distributed_scaling.md)
- [实验 13：检验通信能否与独立计算重叠](reference/labs/13_collective_overlap.md)
- [实验 14：关联各 rank 的 PyTorch 与 Systems 跟踪记录](reference/labs/14_distributed_profiling.md)


<a name="train-with-distributed-state-and-communication"></a>

## 使用分布式状态与通信进行训练

- [实验 15：使用 DDP 训练模型副本](reference/labs/15_ddp_train.md)
- [实验 16：观察 FSDP2 的分片训练状态](reference/labs/16_fsdp2_train.md)
- [实验 17：跟踪专家路由、梯度与分组计算](reference/labs/17_training_expert_parallel.md)
- [实验 18：切分线性层并验证其反向传播](reference/labs/18_training_tensor_parallel.md)
- [实验 19：梯度就绪时即进行规约](reference/labs/19_gradient_overlap.md)
- [实验 20：跟踪反向传播中的流水线与上下文切分](reference/labs/20_parallelism_mechanics.md)
- [实验 21：调优真实 DDP 梯度桶与通信钩子](reference/labs/21_ddp_buckets.md)
- [实验 22：固定全局批大小，调优微批处理](reference/labs/22_fabric_training.md)


<a name="inspect-inference-parallelism"></a>

## 考察推理并行

- [实验 23：将推理 token 路由到持有专家的 rank](reference/labs/23_inference_expert_parallel.md)
- [实验 24：比较推理张量切分的通信模式](reference/labs/24_inference_tensor_parallel.md)
- [实验 25：比较请求副本与张量并行解码](reference/labs/25_fabric_inference.md)


<a name="isolate-network-latency-and-transport"></a>

## 单独分析网络延迟及传输

- [实验 26：区分集合通信延迟与有效载荷吞吐量](reference/labs/26_collective_latency.md)
- [实验 27：测量 GPU 内存的 RDMA 读操作完成延迟](reference/labs/27_rdma_latency.md)
- [实验 28：测试 NCCL 网络适配器选择](reference/labs/28_nic_selection.md)
- [实验 29：测量 NIXL GPU 传输推进过程](reference/labs/29_nixl_transfer.md)


<a name="apply-current-nvidia-training-and-serving-techniques"></a>

## 应用当前 NVIDIA 训练与服务技术

- [实验 30：重叠 Megatron 梯度通信](reference/labs/30_megatron_overlap.md)
- [实验 31：布置分层上下文并行通信](reference/labs/31_context_parallel.md)
- [实验 32：比较 Dynamo 的聚合式与分离式服务](reference/labs/32_dynamo_disaggregation.md)
- [实验 33：测试感知 KV Cache 的请求路由](reference/labs/33_dynamo_routing.md)
- [实验 34：在延迟目标约束下调优服务有效吞吐量](reference/labs/34_serving_goodput.md)

<a name="final-investigation"></a>

## 最终研究

选择一类训练或推理工作负载。在运行候选方案前写下假设，只改变一个控制项，并按反向顺序重复两种方案。解释为什么带宽结果可能与延迟结果不一致。利用后续跟踪记录区分通信尾部耗时与生产者执行延迟，然后决定是否保留变更。纳入正确性、波动及局限；负面结果也可以通过考核。

