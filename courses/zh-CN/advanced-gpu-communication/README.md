> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/README.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="advanced-labs-multi-gpus-multi-nodes-communication-optimization"></a>

# 高级实验：多 GPU、多节点通信优化

[阅读课程](COURSE.md) · **34 个实验** · 预计引导式学习时间：**64 小时**，不含资源准备与排队时间。

沿着互连路径和集合通信，深入分布式训练、推理和服务。对于完整实验路线，请完成 GPU 基础和 GPU 性能优化，然后完成相关的训练或推理基础课程，或者具备等效能力：启动 Slurm 作业、在不开启性能分析的情况下获得正确结果并解读 GPU 时间线。
使用 [GPU 性能工具](../gpu-performance-tools/COURSE.md) 进行性能分析；使用[面向 GPU 性能工程的 PyTorch](../pytorch-gpu-performance-engineering/COURSE.md) 复习张量解读。

<a name="before-the-first-lab"></a>

## 首个实验之前

使用两台各配备八块 H100、节点内具备 NVLink/NVSwitch 且 InfiniBand 处于活跃状态的工作节点。本地实验所用的两台单 GPU TCP 工作节点无法验证该互连。共分配 16 块 GPU；部分机制实验仅使用两个参与 rank。

完成[实验指南](../lab-guide.md#lab-preparation)，检查[版本与环境](VERSIONS.md)，然后在已验证集群上执行[就绪检查](reference/cluster-smoke-test.md)。完整路线从实验 01 的拓扑及 rank 布置检查开始。
对于基础课第 12 课，请阅读至该课，完成[实验 02](reference/labs/02_collective_readiness.md)，验证其布置和正确性结果，再运行[实验 08](reference/labs/08_distributed_collectives.md)。
优化课、专项课程、实验 01 和实验 03–07 均不是此作业的前置条件。两个入口都要求同一已准备和验证的互连环境。实验 08 结束后，返回基础课完成课程。

<a name="runtime-preparation"></a>

## 运行时准备

实验指南中的单条设置命令会在独立且版本固定的环境中准备可用通信运行时、性能分析工具和模型依赖。Dynamo 实验使用较大的模型。在提交实验之前，检查完成摘要中是否有失败或硬件跳过记录。准备工作记录候选软件；不能证明 GPU、互连或服务兼容性。

NIXL 和 Dynamo 在第一个工作节点启动一个作业专用的私有 etcd 进程。两台工作节点的名称均须能够解析为可达的 IPv4 地址。预配置运行时提供 `COURSE_ETCD` 和 `DYNAMO_UCX_PREFIX`；使用其记录的运行时，而不要混入其他环境的库。在性能比较之前，先使用各厂商实验的小型工作负载进行验证。

<a name="learning-route"></a>

## 学习路线

完整路线请遵循下列分组。在选择命令、仪表盘以及结果时保留各个实验的身份。

<a name="qualify-placement-and-fabric"></a>

### 验证布置与互连

- [实验 01：验证 GPU 互连结构和 rank 布置](reference/labs/01_fabric_topology.md)
- [实验 02：验证双节点 H100 平台](reference/labs/02_collective_readiness.md)
- [实验 03：验证分布式训练资源分配](reference/labs/03_training_readiness.md)
- [实验 04：验证双节点推理机制平台](reference/labs/04_inference_readiness.md)
- [实验 05：建立优化平台的约束条件](reference/labs/05_transport_readiness.md)
- [实验 06：比较复制引擎和 SM 的对等通信流量](reference/labs/06_nvlink_bandwidth.md)
- [实验 07：验证 InfiniBand 上的主机与 GPU 内存](reference/labs/07_rdma_bandwidth.md)


<a name="understand-collectives-and-rank-timelines"></a>

### 理解集合通信与 rank 时间线

- [实验 08：测量双节点 NCCL AllReduce](reference/labs/08_distributed_collectives.md)
- [实验 09：测量双节点 NCCL 的消息大小性能曲线](reference/labs/09_nccl_transport_sweep.md)
- [实验 10：在 Slurm 上运行并解读 NVIDIA NCCL Tests](reference/labs/10_nccl_tests_report.md)
- [实验 11：比较扁平式与分层式 AllReduce](reference/labs/11_collective_layout.md)
- [实验 12：比较单 GPU 与双节点 DDP](reference/labs/12_distributed_scaling.md)
- [实验 13：检验通信能否与独立计算重叠](reference/labs/13_collective_overlap.md)
- [实验 14：关联各 rank 的 PyTorch 与 Systems 跟踪记录](reference/labs/14_distributed_profiling.md)


<a name="train-with-distributed-state-and-communication"></a>

### 使用分布式状态与通信进行训练

- [实验 15：使用 DDP 训练模型副本](reference/labs/15_ddp_train.md)
- [实验 16：观察 FSDP2 的分片训练状态](reference/labs/16_fsdp2_train.md)
- [实验 17：跟踪专家路由、梯度与分组计算](reference/labs/17_training_expert_parallel.md)
- [实验 18：切分线性层并验证其反向传播](reference/labs/18_training_tensor_parallel.md)
- [实验 19：梯度就绪时即进行规约](reference/labs/19_gradient_overlap.md)
- [实验 20：跟踪反向传播中的流水线与上下文切分](reference/labs/20_parallelism_mechanics.md)
- [实验 21：调优真实 DDP 梯度桶与通信钩子](reference/labs/21_ddp_buckets.md)
- [实验 22：固定全局批大小，调优微批处理](reference/labs/22_fabric_training.md)


<a name="inspect-inference-parallelism"></a>

### 考察推理并行

- [实验 23：将推理 token 路由到持有专家的 rank](reference/labs/23_inference_expert_parallel.md)
- [实验 24：比较推理张量切分的通信模式](reference/labs/24_inference_tensor_parallel.md)
- [实验 25：比较请求副本与张量并行解码](reference/labs/25_fabric_inference.md)


<a name="isolate-network-latency-and-transport"></a>

### 单独分析网络延迟及传输

- [实验 26：区分集合通信延迟与有效载荷吞吐量](reference/labs/26_collective_latency.md)
- [实验 27：测量 GPU 内存的 RDMA 读操作完成延迟](reference/labs/27_rdma_latency.md)
- [实验 28：测试 NCCL 网络适配器选择](reference/labs/28_nic_selection.md)
- [实验 29：测量 NIXL GPU 传输推进过程](reference/labs/29_nixl_transfer.md)


<a name="apply-current-nvidia-training-and-serving-techniques"></a>

### 应用当前 NVIDIA 训练与服务技术

- [实验 30：重叠 Megatron 梯度通信](reference/labs/30_megatron_overlap.md)
- [实验 31：布置分层上下文并行通信](reference/labs/31_context_parallel.md)
- [实验 32：比较 Dynamo 的聚合式与分离式服务](reference/labs/32_dynamo_disaggregation.md)
- [实验 33：测试感知 KV Cache 的请求路由](reference/labs/33_dynamo_routing.md)
- [实验 34：在延迟目标约束下调优服务有效吞吐量](reference/labs/34_serving_goodput.md)

<a name="completion"></a>

## 完成课程

选择一个训练或推理工作负载。提出假设，改变一个控制项，按反向顺序重复无干扰的基线与候选方案运行，并结合正确性、波动和局限来解释结果。负面结果也可以通过考核。
将匹配的实验产物、拓扑/软件身份、所选仪表盘及相关 rank 或服务器跟踪记录私下保留。

训练侧重解释每秒有效 token 数及集合通信尾部耗时。推理侧重解释首 token 延迟、流式交付及满足延迟目标的请求。实验 32–33 要求等效输出；实验 34 固定发送的请求及由服务器验证的生成 token 工作量，允许答复文本不同且有效吞吐量为零的结果有效。这些约束不可互换。

使用[后续学习方向](NEXT-STEPS.md)查阅可选阅读资料。

<a name="reference-guides"></a>

## 参考指南

- [版本与环境](VERSIONS.md)：候选运行时及验证范围。
- [就绪检查](reference/cluster-smoke-test.md)：布置、传输及厂商软件的验证关卡。
- [实验机制与证据](reference/lab-mechanisms.md)：测量边界与解读。
- [基准测试工作表](reference/benchmark-record.md)：记录受控比较。
- [证据与隐私](reference/evidence-security.md)：安全收集和共享。
- [术语表](GLOSSARY.md)：各实验中使用的术语。

