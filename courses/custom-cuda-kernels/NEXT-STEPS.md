> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/NEXT-STEPS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="where-to-go-next"></a>

# 下一步去哪里

这些可选方向将近期的编程工具与成熟的进阶内核设计结合起来。它们不会替代 CUDA C++20 实验、改变固定版本的开发环境或增加完成要求。下面基于 Python 的工具仅供对比阅读；本课程中学习者的全部内核实现仍采用 C++。
从 Hopper 设计入手，再比较不同抽象层次或更新的硬件。

选择一个方向，把课程推理方法应用到新示例。比较时保留所声明的范围和验证限制。

- **Hopper 线程束专用化持久内核**

  线程束专用化将不同线程束（warp）分配给加载数据和执行矩阵操作等任务。持久化设计让驻留的线程块处理多个工作分块，而不是处理一个分块便结束。二者共同将双缓冲拓展为生产者、消费者和工作分配的显式调度。
  **探究**：什么事件能够证明共享内存缓冲区可以复用？如果某个阶段成为瓶颈，会发生什么？
  **范围**：与 H100 相关的成熟 CUTLASS 进阶设计。具体内核变体有架构与工具链要求；Hopper 和 Blackwell 实现并不采用完全相同的调度方案。
  [学习 CUTLASS Hopper 线程束专用化](https://docs.nvidia.com/cutlass/latest/media/docs/cpp/efficient_gemm.html#hopper-warp-specialization)。

- **CUDA Tile C++ 与编译器管理的分块**

  CUDA Tile 表达以数据分块为单位的操作，编译器负责大部分线程映射、内存搬运和异步执行。它提供不同于手动调度 SIMT 线程的抽象，但并不保证任意代码变快。这是从课程可选 Tile 课到可移植性与控制权衡的下一步。
  **探究**：哪些调优责任转移到编译器，哪些形状、布局和数值选择仍需要你负责？
  **范围**：近期 CUDA 13.3 的发展方向；NVIDIA 文档说明支持 Hopper。它仍是可选、单独验证的工具链路径，而非对 C++20 基线的必需修改。
  [探索 CUDA Tile](https://developer.nvidia.com/cuda/tile) 及
  [CUDA Tile C++ 编译](https://docs.nvidia.com/cuda/cuda-compiler-driver-nvcc/tile-compilation-in-cuda.html)。

- **CuTe DSL 与显式内核抽象**

  CuTe DSL 是基于 Python 的领域专用语言，用布局、张量操作和架构感知原语表达 GPU 内核。它让我们能够通过不同编写接口研究 CUTLASS C++ 中同样的映射决策。它并不是 GPU 上的普通 eager Python 执行。
  **探究**：相较于 CUDA Tile，编写者在布局、异步流水线和矩阵指令方面保留了多少控制权？
  **范围**：不断发展的 CUTLASS 工具。文档所列覆盖范围包含 Hopper 线程束组操作和独立 Blackwell 原语；查阅所选版本的限制。仅用于对比阅读而非 Python 实验。
  [阅读 CuTe DSL 概述](https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/overview.html)。

- **CompileIQ 与编译器配置自动调优**

  CompileIQ 针对特定工作负载搜索编译器配置选项。它探索寄存器分配及指令调度等编译器决策如何影响生成代码，而非改变算法。良好的基准测试目标必须排除错误结果，并避免选择仅有利于某一方便输入的配置。
  **探究**：获胜配置能否在留出验证的形状上保持正确和有效？收益能否抵偿搜索成本？
  **范围**：随 CUDA 13.3 推出的近期工具。其搜索编排使用 Python，所以这里只供阅读。必须记录编译器版本、GPU、数值检查及可复现计时；不预设任何加速收益。
  [阅读 NVIDIA 的 CompileIQ 介绍](https://developer.nvidia.com/blog/extract-more-kernel-performance-with-nvidia-compileiq-auto-tuning/)。

- **Blackwell 张量内存与第五代矩阵指令**

  Blackwell SM100 引入张量内存（TMEM），这是一种片上存储空间，用于其第五代矩阵乘累加指令，即 `tcgen05`。将累加器放在那里会改变矩阵操作、寄存器和同步之间的关系。这是 GPU 基础课程中一般架构比较在指令级别的延伸。
  **探究**：从 Hopper 矩阵内核迁移到该设计时，哪些累加器生命周期与同步假设必须改变？
  **范围**：Blackwell 专项学习，H100/SM90 不可用。不要假设每张 Blackwell 设备均支持所有 SM100 原语；选择文档中指定的架构目标，并相应处理架构专用二进制文件。
  [学习 tcgen05 编程模型](https://github.com/NVIDIA/cutlass/blob/main/media/docs/pythonDSL/mma_docs/tcgen05_programming.rst)。

