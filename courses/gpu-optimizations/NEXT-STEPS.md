> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/NEXT-STEPS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="where-to-go-next"></a>

# 下一步去哪里

这些可选阅读方向将近期发展与成熟高级概念结合起来；它们不增加必做实验，也不改变固定的 H100 环境。选择与观察到的瓶颈匹配的主题，而不仅仅是新产品名称。单独尝试前阅读其当前支持要求；文档可获取不代表课程已完成验证。

选择一个方向，将本课程的推理方法应用于新示例。比较时保持其声明的范围及验证限制。

- **区域编译与提前编译**

  区域编译编译模型中选定的可复用部分，而不是将整个模型作为一个编译单元。提前编译（ahead-of-time compilation）将编译工作移至部署之前。两种方法共同将本课程的预热讨论扩展到启动成本、可复用的已编译区域与稳态执行之间的取舍。
  **调查**：需要执行多少次才能收回编译成本？新形状会使这一计算失效吗？
  **范围**：持续发展的 PyTorch 编译器工具，不限于 Blackwell。导出和后端约束随版本变化；阅读不升级 PyTorch 或增加部署实验。
  [学习区域提前编译](https://docs.pytorch.org/tutorials/recipes/regional_aot.html)。

- **CUPTI 范围分析与性能监控采样**

  CUPTI 是许多性能分析工具底层的 NVIDIA 插桩接口。范围分析为选定区域的工作采集计数器；性能监控采样按时间间隔观察计数器。它们回答不同于单个内核时长测量的问题，有助于解释为何性能分析器重放及观测开销很重要。
  **调查**：何时一个时间序列能揭示被单一汇总测量掩盖的行为？如何测量观测者本身的开销？
  **范围**：持续发展的性能分析 API；NVIDIA 推荐使用 Range Profiling，而非 CUDA 13.0 中弃用的旧 Profiling API。检查设备、工具和计数器访问要求；不要改变管理员权限。
  [探索当前 CUPTI 接口](https://docs.nvidia.com/cupti/)。

- **GPUDirect Storage 与端到端输入路径**

  在受支持路径上，GPUDirect Storage 可在存储与 GPU 内存之间传输数据，而无需中间 CPU 内存拷贝。它将输入流水线分析从工作进程和页锁定缓冲区扩展到存储、文件系统及拓扑。它不会移除应用预处理，也不保证每次传输都采用直接路径。
  **调查**：瓶颈是存储带宽、预处理、传输还是 GPU 工作？所选路径是否确实避免 CPU 暂存？
  **范围**：支持持续演进的成熟高级技术。仅有 H100 不够：必须验证文件系统、驱动和拓扑要求。集群存储改动不在本课程范围内。
  [阅读 GPUDirect Storage 设计指南](https://docs.nvidia.com/gpudirect-storage/design-guide/index.html)。

- **设备发起的通信与 NCCL GIN**

  NCCL 的设备 API 允许 CUDA 内核发起通信，不再仅依赖主机发出的集合通信。GPU 发起的网络通信（GIN）将这一思路扩展至受支持的网络路径。它改变通信的调度位置，以及通信进度与计算如何重叠；不只是另一种主机侧集合通信设置。
  **调查**：哪些同步和缓冲区生命周期责任移到内核中？何时能改善端到端重叠？
  **范围**：近期通信接口；设备 API 支持自 NCCL 2.28 开始，而 GIN 需要合适的更高版本及受支持传输。此处仅概念阅读：Python 实验与双节点基线不假定所需连通性，也不实现设备侧原语。
  [学习 NCCL 设备发起的通信](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/deviceapi.html)。

- **每个有用结果的能耗**

  能效测量完成有用且正确工作所需的能量，而不仅是瞬时功率或 GPU 利用率。NVIDIA 管理库（NVML）提供设备遥测，包括受支持设备上的能量计数器。将这些测量与已完成工作联系起来，可将优化从仅考虑经过时间扩展到时间、能耗及质量约束。
  **调查**：较低功率配置是否会因运行更久而消耗更多能量？仅 GPU 测量排除了什么？
  **范围**：成熟的高级测量概念，并非新硬件功能。检查计数器支持与采样边界；GPU 遥测不包含整个主机或数据中心。保持探索为只读方式。
  [查阅 NVML 设备查询参考](https://docs.nvidia.com/deploy/nvml-api/group__nvmlDeviceQueries.html)。

