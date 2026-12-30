> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-performance-tools/GLOSSARY.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="glossary"></a>

# 术语表

- **Capture（采集）**：记录应用活动或硬件计数器的诊断过程。
- **Counter（计数器）**：度量硬件工作或活动的指标，例如已传输字节数或已执行指令数。
- **CUDA**：NVIDIA 的并行编程平台，以及用于提交 GPU 工作的软件接口。
- **CUDA event（CUDA 事件）**：CUDA stream 中的标记，用于追踪完成状态、控制依赖工作顺序，或在启用计时功能时测量设备侧经过时间。
- **Datasource（数据源）**：Grafana 配置的、用于查询后端的连接。
- **DCGM**：NVIDIA Data Center GPU Manager，提供 GPU 健康状态与采样遥测功能。
- **Grafana**：查询数据源并将结果展示在面板中的可视化应用。
- **Kernel（内核）**：启动后由 GPU 线程执行的函数。
- **Marker（标记）**：标识应用执行中某个时刻的注解。
- **Measurement region（测量区间）**：应用中被选定用于观察的阶段，通常使用 NVTX range 命名。
- **Nsight Compute**：NVIDIA 的性能分析器，针对选定的 GPU 内核，采集硬件计数器并进行基于重放的分析。
- **Nsight Systems**：NVIDIA 的时间线性能分析器，记录主机活动、GPU 工作、传输及其相互关系。
- **NVTX**：NVIDIA Tools Extension Library，为命名 marker 和 range 提供注解 API，本身不会同步 GPU 工作。
- **Occupancy（占用率）**：每个 SM 的实际驻留 warp 数相对于其支持的最大驻留 warp 数的比例；仅凭占用率无法确定性能。
- **Operator（算子）**：对张量执行的框架操作，可以触发 CPU 工作及一个或多个 GPU 内核。
- **Pushgateway**：课程发布程序通过它暴露已验证的基准测试 gauge 指标，以便采集端抓取。
- **PyTorch profiler**：框架性能分析器，将算子与 CPU 活动和 CUDA 工作关联起来。
- **Range（区间）**：覆盖应用中一个命名区间的注解；其主机侧时长不必等于 GPU 执行时长。
- **Replay（重放）**：性能分析器为了采集不同组的计数器而重复执行。
- **SM**：流式多处理器，调度 warp 并提供执行及存储资源的 GPU 硬件单元。
- **Telemetry（遥测）**：设备或节点运行条件的采样观测。采样可能错过短时活动，不可替代工作负载计时。
- **VictoriaMetrics**：课程仪表板使用的指标存储与查询后端。
- **VMAgent**：抓取指标端点并将样本转发至指标存储系统的代理。
- **Warp（线程束）**：在这些课程涉及的 GPU 上，一组由 32 个 CUDA 线程组成的执行单元，指令应用于参与执行的 lane。
- **Workload（工作负载）**：一次运行选定的问题规模及输入配置。

