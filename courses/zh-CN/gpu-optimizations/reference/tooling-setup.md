> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/tooling-setup.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="diagnostic-tooling-reference"></a>

# 诊断工具参考

[实验指南](../../lab-guide.md#lab-preparation) 负责软件准备与私有 Grafana 交接。其中独立的“浏览 Grafana 和 Nsight 性能分析器”部分解释如何在分配的 GPU 上验证 Systems 和 Compute 捕获。在所有课程中使用相同的已验证版本。Soperator 提供现有 DCGM 采集器、VMAgent 和本地 VictoriaMetrics 数据库；不要为这些实践部署另一套采集器或数据库。

PyTorch Profiler 在高级实验中仍有助于分析算子分派。采集独立 Nsight 追踪时，使用显式仅外部分析器分支，使两个 CUDA 性能分析器不竞争同一进程。性能分析、检查器和遥测回答不同问题；使用重复的未分析运行与实验的正确性契约确认优化。

<a name="what-each-tool-can-prove"></a>

## 各工具能够证明什么

| 工具 | 适当证据 | 无法单独证明的内容 |
| --- | --- | --- |
| `nvidia-smi` | 设备可见性、分配、内存使用、时钟、功率、温度、粗粒度活动 | 内核效率或源码级瓶颈 |
| DCGM | 跨 GPU、节点、rank 和时间的健康与区间活动 | 由哪个算子、内核或指令导致该区间 |
| DCGM Exporter | 面向仪表盘及告警的、受保护的选定 DCGM 字段时间序列视图 | 内核根因，即使某区间与减速关联 |
| PyTorch Profiler | 算子 CPU/CUDA 时间、调用次数、形状、拷贝、分配和框架到内核的映射 | 采集范围之外的整个系统调度 |
| NVTX | `forward`、`backward`、`prefill` 或 `profile_region` 等语义阶段标签 | 本身不能提供任何性能指标 |
| Nsight Systems | CPU 间隙、CUDA API、内核、拷贝、同步、NCCL、rank 不均衡及重叠 | 算术强度或详细内核流水线限制 |
| Nsight Compute | 一个选定内核的 Roofline 位置、吞吐量、内存流量、调度器、停顿及占用率 | 本身不能证明端到端延迟或吞吐量 |
| `nvbandwidth` | 已声明主机/设备或设备/设备拷贝路径、大小、方向及并发度的带宽或延迟 | NCCL 集合通信性能或应用吞吐量 |
| NCCL Tests | 具名集合通信与消息大小扫描的正确性和算法/总线带宽曲线 | 框架调度、重叠、有用模型进度或应用加速 |
| vLLM Bench | 某个已指定版本 vLLM 引擎工作负载的启动、延迟、吞吐量或在线服务行为 | 跨引擎标准或内核级解释 |
| AIPerf | 请求分布、TTFT、ITL、端到端延迟、请求速率及 token 吞吐量 | 无服务器及性能分析证据时的内核根因 |
| MLPerf | 仅在遵循官方规则、场景、数据集、质量目标、审计及检查器时提供可比的全系统结果 | 非正式课程实验属于 MLPerf 结果 |

对于 NCCL Tests，根据训练或服务设计选择操作，而非习惯性地仅运行 AllReduce。DDP 通常需要 AllReduce；FSDP 式分片使用 AllGather 和 ReduceScatter；张量并行布局可能使用 AllReduce、AllGather 或 ReduceScatter；专家路由需要 AllToAll。扫描实际消息大小，并同时报告算法带宽和总线带宽，包含精确操作、rank 数量、拓扑及构建。然后分析真实 PyTorch 工作负载，因为优秀的合成曲线不能证明框架将同一集合通信与有用计算重叠。

若问题是底层拷贝路径本身，先于 NCCL Tests 使用 `nvbandwidth`。若问题是集合通信，则使用 NCCL Tests。若问题是应用行为，则使用 PyTorch 或服务负载。对于针对性 vLLM 研究，使用 `vllm bench` 等引擎原生客户端；服务级延迟与吞吐量使用端点负载客户端；只有实际复现正式基准测试契约时才使用 MLPerf。

<a name="permissions-and-profiler-coordination"></a>

## 权限与性能分析器协调

在分配的工作节点中，`nsys status -e` 报告捕获先决条件，`ncu --list-sets` 列出已安装采集集。这些是诊断检查。软件准备不会执行捕获；运行实验指南中的性能分析探针测试并检查报告，确定所选运行时的捕获就绪情况。

`ERR_NVGPUCTRPERM` 类错误是应记录的权限阻碍。将其上报给集群所有者；不要削弱主机安全。DCGM 性能分析字段与开发者性能分析器可能争用相同计数器。DCGM 暂停与恢复是整个主机引擎范围的操作，因此只有站点所有者应协调它们。分析一个短暂、具代表性的工作负载并保留未分析的计时运行，因为性能分析开销使验收计时失效。

<a name="evidence-privacy"></a>

## 证据隐私

性能分析器报告、导出器序列、基准测试报告及遥测可能包含主机路径、命令行、设备标识符、模型元数据或请求内容。即使实验使用合成数据，也将每份原始工件视为私有。分享任何结果前遵循 [evidence-security.md](evidence-security.md)。

<a name="apply-the-networking-tools-in-lesson-order"></a>

## 按课程顺序应用网络工具

高级通信课程负责有界网络实验：实验 01 检查拓扑，实验 09 测量 NCCL 消息大小曲线，实验 10 运行 NCCL Tests。先映射拓扑与选定传输机制，再阅读消息大小曲线，然后在新进程中改变一个作业局部设置。高级实验 12 和 13 负责后续应用扩展与重叠检查。NCCL Tests 使用自己的 MPI 二进制文件和启动器；PyTorch 实验使用 torchrun。两个运行时必须独立记录所加载 NCCL 版本。可选上游调优报告和逐迭代列是诊断扩展，而非课程解析器接受的标准表。

