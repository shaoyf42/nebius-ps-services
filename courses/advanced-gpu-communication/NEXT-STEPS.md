> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/NEXT-STEPS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="where-to-go-next"></a>

# 后续学习方向

这些可选方向在已完成的实验基础上进行扩展，不增加课程完成要求。

- **先扩大工作负载，再扩大结论的适用范围**

  小规模运行的数值结果验证通过后，在更大的 Transformer 和有代表性的 token 长度上重复条件匹配的比较。检查计算、内存或通信是否成为限制阶段。长时间训练还需要收敛性证据；短暂的合成训练轨迹不能证明最终模型质量。

  [Megatron Bridge 训练文档](https://docs.nvidia.com/nemo/megatron-bridge/latest/)

- **研究 GPU 主动发起通信**

  建立主机发起通信的基线后，研究 NVSHMEM 和设备主动发起的通信。思考哪些同步和通信推进工作转移到 GPU、哪些顺序保证发生变化，以及在信任重叠之前如何验证数据。这些是可选扩展，而非安装要求。

  [NVIDIA NVSHMEM 文档](https://docs.nvidia.com/nvshmem/api/)

- **扩展专家并行服务**

  利用已有的专家路由练习来区分分发量、token 不均衡与合并成本。生产环境 MoE 后端需要单独验证模型、传输与正确性。不要将稠密模型服务结论直接套用于路由模型，也不要假设需要 Blackwell 硬件的技术在 H100 上可用。

  [NVIDIA Dynamo 文档](https://docs.nvidia.com/dynamo/)

