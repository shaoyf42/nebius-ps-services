> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/NEXT-STEPS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="where-to-go-next"></a>

# 下一步学习方向

这些可选方向扩展训练课程，但不增加必修实验，不改变 H100 环境，也不意味着已通过生产规模验证。它们包括新近的工具和实现不断发展的成熟概念。先从模型互操作性或数值配方开始；能解释课程中的检查点及并行机制后，再学习分布式主题。

选择一个方向，将课程中的推理方法应用至新的示例。在比较时保持明确的范围与验证限制。

- **Megatron Bridge 与检查点互操作性**

  Megatron Bridge 通过检查点转换和训练配方连接 Hugging Face 模型表示与 Megatron Core 分布式训练表示。迁移模型不仅是复制张量文件：配置、参数命名及划分必须保持相同计算。
  **研究**：哪些配置和数值检查可以证明转换到 Megatron 并转回之后，模型保持不变？
  **范围**：不断发展的 NVIDIA 工具；文档记录 2026 年 6 月 22 日发布 0.5.0 版本。转换支持和内存要求因模型而异；可用配方不一定能放入一块或两块 H100。
  [探索 Megatron Bridge](https://docs.nvidia.com/nemo/megatron-bridge/latest/)。

- **分块缩放低精度训练**

  低精度配方不仅指定数据类型，还指定前向和反向张量的缩放、舍入及表示方式。分块缩放格式为成组数值分配缩放因子，引入额外元数据和布局决策。这将 FP8 课程扩展至数值精确性、转置与缓冲区存储之间的关系。
  **研究**：为什么转置采用分块缩放的张量可能需要重新量化，哪些额外缓冲区应计入内存预算？
  **范围**：成熟的 FP8 基础及更新的格式。普通 FP8 路径可面向 H100；文档中的原生 MXFP8 和 NVFP4 训练路径面向 Blackwell。不要将这些格式视为可互换的 H100 设置。
  [学习 Transformer Engine 的 FP8 与 FP4 入门指南](https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/examples/fp8_primer.html)。

- **训练弹性与恢复边界**

  弹性结合检测失败或停滞的工作、保存可恢复状态以及从有效点重启。它将检查点正确性扩展为运维问题：谁检测故障、协调 worker，并决定哪些状态可信？
  **研究**：如何区分慢但正常的训练步与挂起，而不反复丢弃有效工作？
  **范围**：成熟问题，恢复工具不断发展。Megatron Bridge 文档介绍仅适用于 Slurm 的容错/抢占集成及实验性的重新运行或进程内重启功能。这些需要独立资格验证，而不是改变本课程由学习者管理的调度器。
  [阅读训练弹性指南](https://docs.nvidia.com/nemo/megatron-bridge/latest/training/resiliency.html)。

- **DeepEP 与专用专家分发**

  DeepEP 为混合专家（MoE）模型提供 token 分发和合并通信。替换通用分发器会改变通信缓冲区、路由元数据及重叠情况，同时专家计算概念上保持不变。工程任务是在测量完整训练步的同时保持 token 核算和训练语义。
  **研究**：改变分发器时必须保持哪些输出、梯度及路由检查有效？
  **范围**：不断发展的实现。当前上游要求包括兼容 Hopper 的硬件及适当的 NVLink/RDMA 连接。不要因拥有 H100 或更广泛集成页面中的声明便推断支持；请检查确切分发器版本和拓扑。
  [阅读 DeepEP 的要求](https://github.com/deepseek-ai/DeepEP) 与
  [NVIDIA 的专家并行集成指南](https://docs.nvidia.com/nemo/megatron-bridge/latest/parallelisms.html#deepep-and-hybridep-optimizations)。

- **层次化上下文并行**

  层次化上下文并行在 GPU 组内和组间使用不同通信模式来划分长上下文工作。它将网络拓扑纳入执行计划：快速本地组和较慢的组间链路不必采用相同交换策略。
  **研究**：何时组内 All-to-All 交换加上组间环形通信比在各处汇集所有键/值张量更合适？
  **范围**：支持能力不断发展的高级分布式研究。组大小、序列整除性、键/值头数及 Transformer Engine 版本限制有效配置。本课程的双 rank 机制实验不能展示生产级层次扩展。
  [学习层次化上下文并行](https://docs.nvidia.com/nemo/megatron-bridge/latest/training/hierarchical-context-parallel.html)。

- **混合状态空间与注意力模型**

  状态空间序列层在由一个序列步传递到下一个序列步的状态中概括此前输入。每个新输入更新该状态并从中产生输出。Mamba 使用依赖输入的规则控制状态保留的信息。混合模型将这些层与注意力结合。其计算和状态要求不同于全注意力 Transformer。考察它们可检验哪些有关激活值内存、重计算和并行的假设能推广至实验中的模型之外。
  **研究**：当状态空间层替换注意力层时，哪些保存的激活值及反向计算会发生变化？
  **范围**：不断发展的模型配方，并非等价计算优化。改变架构需要适合的权重或训练，以及模型专用内核与并行支持。不意味着一块 H100 足以容纳模型。
  [探索 NVIDIA 的 Nemotron 3 Nano 混合架构指南](https://docs.nvidia.com/nemo/megatron-bridge/latest/models/nemotron/nemotron3-nano.html)。

