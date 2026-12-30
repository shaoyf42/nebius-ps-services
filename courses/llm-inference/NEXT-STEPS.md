> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/NEXT-STEPS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="where-to-go-next"></a>

# 下一步

这些可选方向将推理机制扩展到不断发展的服务系统及成熟的高级度量概念。它们不改变课程固定的环境，也不增加完成门槛。文档声称支持，并不能证明 H100 部署实际可用。先从有效吞吐量或算子内核选择入手；了解请求时间线、缓存所有权及传输成本之后，再学习分布式主题。

选择一个方向，将课程的推理方法应用于新的示例。在比较中保持所声明的范围及验证限制。

- **跨内存层级的 Dynamo 缓存感知路由**

  缓存感知路由利用可复用的前缀状态及当前负载选择工作进程。当缓存状态可以在 GPU 内存、CPU 内存及存储设备之间迁移时，路由器还需要准确了解状态所在位置。卸载能够工作与路由具备有效可见性是两项不同能力。
  **探究**：是否可能卸载成功但路由器不知道可复用前缀？这将如何改变请求部署？
  **范围**：不断发展的分布式服务。支持情况取决于后端/版本；开发文档包含规划中或验证不完整的路径。额外容量与传输必须在双节点基线之外进行验证。
  [学习 KV 感知路由](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/kv-aware-routing)与
  [卸载支持矩阵](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/offloading-support-matrix)。

- **FlashInfer 与推理算子内核选择**

  FlashInfer 为注意力、矩阵乘法和 MoE 执行提供经过优化的构建组件。它是算子内核层，而不是服务引擎的完整替代品。超越 SDPA 实验意味着检查形状适用性、缓存布局、初始化成本以及更快的内核是否改善整个请求。
  **探究**：如何区分首次使用编译、预热后的内核时间与端到端请求延迟？
  **范围**：不断发展的开源项目，其发布页面记录 2026 年 8 月 29 日发布的 v0.6.18。支持 H100，但个别低比特或特定架构路径的要求更严格。
  [阅读 FlashInfer 支持信息](https://github.com/flashinfer-ai/flashinfer)及
  [发布要点](https://flashinfer.ai/releases/)。

- **单个草稿模型之外的推测解码**

  推测解码提出候选 token，并使用目标模型进行验证。较新的提议方法使用学习到的草稿特征、模型特定的多 token 预测（MTP）或重复 token 模式。其设置成本及接受行为不同，因此方法选择取决于工作负载，而非自动加速。
  **探究**：基于重复的提议在何时可以超越神经网络草稿？非重复提示词会发生什么？
  **范围**：不断发展的 TensorRT-LLM 功能，包括 EAGLE 3 与 MTP 相关路径。检查准确的模型、草稿、后端与采样保证；仅有方法名称无法证明 H100 支持或保持分布的输出。
  [比较 TensorRT-LLM 的推测方法](https://nvidia.github.io/TensorRT-LLM/features/speculative-decoding.html)。

- **使用 Model Optimizer 进行量化感知蒸馏**

  量化感知蒸馏使用较高精度教师模型的输出，帮助量化学生模型恢复压缩时损失的质量。它将训练后量化评估扩展为同时具有训练成本的部署决策。目标是保持应用行为，而非仅获得更小的检查点。
  **探究**：恢复基准测试准确率，是否也能保持预期应用的质量？
  **范围**：不断发展的 NVIDIA Model Optimizer 工作流程。FP8 部署可以面向 Hopper；原生 NVFP4 计算面向 Blackwell。分别规划教师/学生内存与训练预算。这是面向部署的阅读；训练机制仍属于训练课程。
  [学习 Model Optimizer 的 QAT 和 QAD 方案](https://github.com/NVIDIA/Model-Optimizer/blob/main/examples/llm_qat/README.md)。

- **多模态编码–Prefill–Decode 服务**

  多模态请求可能需要编码器，将图像或其他输入转为语言模型可使用的表征。将编码与 Prefill、Decode 分离，引入另一个工作进程池、队列与传输边界。仅文本 token 吞吐量已无法描述完整请求。
  **探究**：编码器的等待、执行及传输用时应当如何体现在首 token 延迟中？
  **范围**：不断发展、特定模型的分布式架构。图像 URL、预计算嵌入等输入形式具有不同的后端支持。传输、资源分配和 GPU 容量需要单独验证；这不是必修的双 H100 练习。
  [阅读 Dynamo 编码器分离指南](https://docs.dynamo.nvidia.com/dynamo/multimodal/encoder-disaggregation)。

- **AIPerf 有效吞吐量与服务级别达成率**

  有效吞吐量统计单位时间内完成的可接受请求。服务级别达成率是满足声明目标的请求比例，例如同时满足首 token 延迟与 AIPerf 每请求 token 间延迟限制。这些度量补充总体吞吐量：每秒可接受完成数增加的同时，慢请求比例仍可能不符合要求。
  **探究**：有效吞吐量最高的配置能否不满足 99% 请求达到所有服务级别目标（SLO）的要求？
  **范围**：不断发展的 AIPerf 工具中成熟的度量区别，不特定于 Blackwell。使用经过验证的端点，并检查客户端指标定义、分母及版本。
  [学习 AIPerf 有效吞吐量与达成率](https://docs.nvidia.com/aiperf/tutorials/metrics-analysis/benchmark-goodput-with-ai-perf)。

