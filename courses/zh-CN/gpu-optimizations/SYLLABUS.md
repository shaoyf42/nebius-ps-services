> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/SYLLABUS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="syllabus"></a>

# 教学大纲

如需复习张量阅读方法，请使用 [面向 GPU 性能工程的 PyTorch](../pytorch-gpu-performance-engineering/COURSE.md)，这是一门带注释示例、不含实验的简明可视化课程。

<a name="hardware-routes"></a>

## 硬件路线

**基础路线** 使用两个工作节点，各有一块 H100。其 TCP/IP 节点间路径不代表 GPU 互连优化；在此运行单 GPU 实践。

分布式实践现在属于 [高级实验：多 GPU 多节点通信优化](../advanced-gpu-communication/COURSE.md)。该课程需要经过验证的双工作节点、十六块 H100 集群，也可以在单 GPU 资源分配下运行本地实验。此处的概念课仍是有用的先修内容。

实验准备会在任何 `sbatch` 提交前建立私有日志目录；Slurm 写入 `results/<lab>/logs/<job>.out` 和 `.err`。结果 JSON 仍是权威实验记录。`small` 和 `large` 选择工作负载预设，独立于基线/候选方案选择。验证、建模和固定服务端实验可在两种配置中使用相同的有效参数；比较前阅读实验指南和结果配置。

首次实验前阅读 [GPU 性能工具](../gpu-performance-tools/COURSE.md) 课程。现有课程序号保持稳定；分布式实验链接使用新的高级课程标识。每项实验遵循测量 → 检查 → 预测 → 改变一个变量 → 重新测量 → 解释。

概念与本地实践路线预计指导学习时间：**44 小时**，不含资源供应及排队时间。

<a name="learning-progression"></a>

## 学习进阶

从第一课的 **目标** 开始，再阅读 **工作原理** 及工作流程图。它定义主题，解释其重要性和工作原理，并在引入详细工程要求前逐步演示一个小例子。该介绍不假定具备 CUDA 或模型训练专业知识。专门课程仍将基础与优化课程作为实践先修知识。

每课遵循 **目标 → 工作原理 → 实践 → 心智模型**。实践前遵循 [实验准备](../lab-guide.md#lab-preparation)，阅读单条设置命令的完成摘要，再遵循课程路线。每课的实践部分确定活动并链接到对应实验。实验介绍目的、展示源码，并提供运行及检查结果的命令。根据教学大纲区分阅读预习与完整执行。

依编号顺序阅读概念课：工作负载与测量（1–3）、本地优化（4–10）、通信与扩展（11–12）、库优先决策（13），然后是互连拓扑、GPU 内存注册与 rank 时间线（14–16）。在基础集群上完成本地实践。分布式执行遵循高级课程自己的实验路线，在训练或服务实验前验证拓扑与传输。

遵循编号概念路线；分布式实践链接打开专门的高级课程。实验编号是标识符，而不是执行顺序；使用每课安排的活动与实验指南中的先决条件。预习指检查说明或代码，而非运行高级实验。后续课程增加新的解释或检查时，再回到重复出现的实验。

| 部分 | 课次 | 实践成果 |
| --- | --- | --- |
| 实验契约 | 1–3 | 固定等价工作量、正确测量并选择针对性证据 |
| 本地优化 | 4–10 | 调优执行/数据路径并诊断本地不均衡 |
| 通信与扩展 | 11–12 | 解释已验证的通信路径、固定工作量扩展和重叠 |
| 本地整合与决策 | 13 | 选择最小且有据可依的干预 |
| 高级 GPU 互连 | 14–16 | 解释对等路径、GPU 内存注册和 rank 时间线 |

<a name="lesson-by-lesson-route"></a>

## 逐课路线

| 课次 | 主题 | 需要培养的能力 | 本阶段实践 |
| --- | --- | --- | --- |
| 1 | 受控 GPU 优化 | 固定工作负载、正确性容差及重要的结果 | 基线工作表；双节点预检属于第 11 课 |
| 2 | 异步性能测量 | 区分设备经过时间间隔与同步后应用计时 | 实验 01、02 |
| 3 | 性能证据与性能分析 | 选择时间线或计数器工具验证一个假设 | 实验 07，再做实验 14 的同步案例；其余案例仅预习 |
| 4 | 提交开销与内核融合 | 不改变操作地减少分派和中间工作 | 实验 03 |
| 5 | 可复用的 GPU 执行计划 | 识别图重放所需的稳定地址与执行 | 实验 04 |
| 6 | 输入就绪与传输重叠 | 保持有效输入批次就绪并维持样本所有权 | 实验 05，然后实验 19 的输入重叠 |
| 7 | 张量布局与内存流量 | 减少不必要拷贝并改进物理访问模式 | 复用实验 03 进行流量台账记录；预习实验 10；流水线布局扩展 |
| 8 | 内存分配与所有权 | 区分存活张量内存、分配器储备和生命周期 | 实验 12，然后实验 20 的输出所有权 |
| 9 | 高效的数值库执行 | 通过显式正确性关卡比较适合库的形状与精度 | 实验 10 |
| 10 | 并行不均衡与完成尾部 | 定位完成时间受线程通道、块还是尾部波次限制 | 实验 15 |
| 11 | GPU 通信路径与性能 | 验证传输机制，阅读消息大小曲线并测试一个作业内改动 | [高级实验 05](../advanced-gpu-communication/reference/labs/05_transport_readiness.md); [高级实验 09](../advanced-gpu-communication/reference/labs/09_nccl_transport_sweep.md); [高级实验 10](../advanced-gpu-communication/reference/labs/10_nccl_tests_report.md) |
| 12 | 分布式扩展与通信重叠 | 固定全局工作量并识别暴露的集合通信时间 | [高级实验 12](../advanced-gpu-communication/reference/labs/12_distributed_scaling.md); [高级实验 13](../advanced-gpu-communication/reference/labs/13_collective_overlap.md) |
| 13 | 选择优化层次 | 选择有维护支持的优化层次并论证保留/拒绝决策 | 实验 09、16 |
| 14 | GPU 互连拓扑与对等流量 | 验证 rank/GPU 放置并比较所有 56 条有方向的对等路径 | [高级实验 01](../advanced-gpu-communication/reference/labs/01_fabric_topology.md); [高级实验 06](../advanced-gpu-communication/reference/labs/06_nvlink_bandwidth.md) |
| 15 | 通过 InfiniBand 访问 GPU 内存 | 验证传输字节、区分 GPU 注册路径并调优队列深度 | [高级实验 07](../advanced-gpu-communication/reference/labs/07_rdma_bandwidth.md) |
| 16 | 通信所有权与 rank 时间线 | 比较集合通信布局并关联跨 rank 的 PyTorch/Nsight 追踪 | [高级实验 11](../advanced-gpu-communication/reference/labs/11_collective_layout.md); [高级实验 14](../advanced-gpu-communication/reference/labs/14_distributed_profiling.md) |

<a name="readiness-checkpoints"></a>

## 就绪检查点

第 3 课后，描述瓶颈假设及能够推翻它的证据。第 10 课后，解释空闲时间属于本地工作负载还是调度器。第 11 课中验证拓扑和传输机制，然后解释集合通信大小曲线，再改变一个设置。只有此后才在第 12 课比较单 rank 与双 rank 的应用执行。第 13 课的基础路线综合实验整合本地决策；第 16 课后用互连证据重新审视它。最终决策必须保持正确性并包含独立重复运行。

<a name="completion"></a>

## 完成标准

完成有性能分析器证据支持的综合实验，包括基线、一项受控改动、正确性检查、重复测量及限定范围的保留/拒绝决策。

