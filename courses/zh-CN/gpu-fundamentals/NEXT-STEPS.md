> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-fundamentals/NEXT-STEPS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="where-to-go-next"></a>

# 下一步学什么

这些可选阅读方向结合近期发展和成熟的高级概念，并非附加课程或实验要求。课程仍以 H100 为基础。在独立环境中实验之前，检查链接中的发布版本和硬件要求：当前文档并不意味着某特性已经在本课程中通过验证。先从架构比较入手，然后选择符合你预计使用系统的方向。

任选一个方向，将课程的推理方法运用到新示例中。比较时保留其声明范围和资格验证限制。

- **Blackwell 架构与可迁移性能推理**

  Blackwell 是更新的 NVIDIA GPU 架构，保留 CUDA 执行模型，但改变资源限制、内存容量和支持的操作。将其调优指南与 Hopper 比较，有助于区分局部性和延迟隐藏等持久的理念与特定于芯片的调优决策。
  **研究**：转向某款 Blackwell GPU 时，H100 占用率或 Roofline 计算中的哪些假设需要替换？
  **范围**：较新硬件的比较，并非 H100 特性升级；不同 Blackwell 计算能力的资源未必相同。
  [阅读 NVIDIA Blackwell 调优指南](https://docs.nvidia.com/cuda/blackwell-tuning-guide/)。

- **Vera Rubin 与机架级计算**

  NVIDIA Vera Rubin 平台结合 CPU、GPU 和互联，构建更大的计算系统。其 NVLink 6 互联结构连接纵向扩展系统内部的 GPU，而网络技术在横向扩展时连接不同系统。这将课程的拓扑词汇扩展到单张 GPU 的独立分析之外。
  **研究**：哪些通信留在纵向扩展互联结构内，哪些跨越网络边界？
  **范围**：当前厂商平台方向；必须分别检查硬件、部署可用性和拓扑。两个独立 H100 节点无法复现该平台。
  [探索 NVIDIA Vera Rubin 平台](https://www.nvidia.com/en-us/data-center/technologies/rubin/)。

- **统一内存、HMM 与硬件一致性**

  统一内存（Unified Memory）提供 CPU 和 GPU 可访问内存的共享编程视图。异构内存管理（HMM）是 Linux 用于协调 CPU 和设备对进程内存访问的支持，让受支持的 GPU 使用普通系统内存分配。Grace Hopper 等系统提供的硬件一致性使用硬件，根据平台内存规则保持 CPU 和 GPU 共享数据视图一致。页是虚拟内存系统管理的固定大小区域。页迁移在内存位置之间移动页的物理存储；远程访问则在数据原地使用它们。这些机制成本不同。共同地址空间不意味着所有访问速度相同：放置和互联仍很重要。
  **研究**：如何区分本地 GPU 内存访问、远程访问和页迁移？
  **范围**：具有不断演进的平台支持的成熟概念。HMM 要求适当的操作系统/驱动配置；普通 H100 主机并非 Grace Hopper 系统。
  [学习 CUDA 统一内存](https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/unified-memory.html)。

- **CUDA Python 1.0 和显式运行时控制**

  CUDA Python 通过 Python 暴露 CUDA 功能。其 1.0 发行版发展了张量框架之下的低层路径：应用能通过 `cuda.core` 等组件显式管理设备、流、内存与图。了解这一层有助于解释 PyTorch 通常代你处理哪些职责。
  **研究**：两个 Python 库共享设备内存分配时，谁拥有该分配及其生命周期？
  **范围**：近期软件方向，在 NVIDIA 2026 年 5 月 26 日的 CUDA 13.3 公告中说明。仍需检查软件包、工具包和驱动要求；无需更改课程依赖。
  [阅读 CUDA Python 发布概览](https://developer.nvidia.com/blog/nvidia-cuda-13-3-enhances-gpu-development-with-tile-programming-in-c-compiler-autotuning-and-python-updates)。

- **GPU 机密计算与认证**

  机密计算（confidential computing）旨在数据处理时保护数据，而不仅是在存储或传输时。认证（attestation）在工作负载信任设备之前检查其身份与安全状态的证据。这为本课程的运维健康模型增加了安全边界：健康的 GPU 和受信任的执行环境是不同的陈述。
  **研究**：成功的 GPU 认证能够证明什么，哪些应用或主机风险仍在此证据范围外？
  **范围**：成熟的高级安全主题，工具仍不断发展。存在受支持的 Hopper 配置，但要求符合条件的机密计算平台；不要为本阅读练习更改集群安全模式。
  [学习 NVIDIA GPU 认证](https://docs.nvidia.com/attestation/attestation-client-tools-sdk/latest/gpu_and_switch_attestation.html)。

