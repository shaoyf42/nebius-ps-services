> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/cluster-smoke-test.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="cluster-smoke-test-runbook"></a>

# 集群冒烟测试操作手册

**硬件范围：** 本地 GPU 检查使用一块完整的非 MIG H100。已经验证的高级集群可提供单 GPU 资源分配。分布式工作遵循高级课程独立的互连验证。

这是一份目标环境验证清单，不是课程执行顺序。遵循 [课程](../COURSE.md) 学习路线，在运行每项实践之前通过相应的安全/设置关卡。分布式和可选检查验证相应路径；它们不是早期不使用这些路径的单 GPU 课程的先决条件。

在 `gpu-optimizations` 课程根目录运行。将 JSON 结果、Slurm 输出、性能分析器报告和环境元数据保持私密。仅分享符合 [evidence-security.md](evidence-security.md) 的脱敏摘要。性能分析运行解释行为；带插桩的持续时间不是验收计时。

在 [实验指南](../../lab-guide.md#lab-preparation) 中完成共享准备并查看完成摘要。提交前遵循实验指南对任何失败或硬件跳过的指导。准备过程创建私有结果/日志目录，并记录已安装运行时标识；启动器恢复该运行时。将凭据与验证证据共同保留。目录权限不能替代集群存储和访问控制策略。

<a name="compute-node-tooling"></a>

## 计算节点工具

```bash
sbatch slurm/tooling_preflight.sbatch
```

记录 PyTorch、CUDA、驱动、Nsight 和 DCGM 版本或明确缺失。服务客户端验证属于 LLM 推理环境。不要在可分享摘要中记录主机名、可执行文件路径、GPU UUID 或其他资产标识。当某命令或权限不可用时，仅停止依赖它的性能分析实践；不要用猜测代替缺失证据。

<a name="measurement-discipline"></a>

## 测量纪律

```bash
sbatch slurm/01_timing_basics.sbatch --workload small
sbatch slurm/02_sync_trap.sbatch --workload small
```

如果学习者无法解释计时边界或定位每次同步，则停止。

<a name="practical-profiler-workshop"></a>

## 性能分析器实践研讨实验

首先保留未分析的基线和候选方案分布：

```bash
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case sync --mode baseline
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case sync --mode optimized
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case memory --mode baseline
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case memory --mode optimized
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case compute --mode optimized
```

使用 Nsight Systems 比较同步与启动机制：

```bash
sbatch slurm/14_profiler_bottlenecks.sbatch --profiler nsys --workload small --case sync --mode baseline
sbatch slurm/14_profiler_bottlenecks.sbatch --profiler nsys --workload small --case sync --mode optimized
sbatch slurm/14_profiler_bottlenecks.sbatch --profiler nsys --workload small --case launch --mode baseline
sbatch slurm/14_profiler_bottlenecks.sbatch --profiler nsys --workload small --case launch --mode optimized
```

仅在选择了重要范围与内核后使用 Nsight Compute：

```bash
NCU_SET=roofline NCU_SECTIONS=MemoryWorkloadAnalysis,SchedulerStats,WarpStateStats,Occupancy sbatch slurm/14_profiler_bottlenecks.sbatch --profiler ncu --workload small --case memory --mode baseline
NCU_SET=roofline NCU_SECTIONS=MemoryWorkloadAnalysis,SchedulerStats,WarpStateStats,Occupancy sbatch slurm/14_profiler_bottlenecks.sbatch --profiler ncu --workload small --case memory --mode optimized
NCU_SET=roofline NCU_SECTIONS=MemoryWorkloadAnalysis,SchedulerStats,WarpStateStats,Occupancy sbatch slurm/14_profiler_bottlenecks.sbatch --profiler ncu --workload small --case compute --mode optimized
```

提交 Nsight Compute 作业前，在预检输出中确认每个请求的集合及区段名称；名称和组成取决于工具版本。Nsight Systems 证据必须识别时间线间隙、阻塞 API、内核间距、拷贝或重叠。Nsight Compute 证据必须指明选定内核，并区分有依据的算法估计与报告得出的算术强度、实际吞吐量、流量、调度器、停顿和占用率证据。逐元素案例没有可移植的算法 FLOP 计数。如果性能分析器访问不可用，记录确切阻碍，不要声称已得到这些发现。

<a name="optimization-mechanisms"></a>

## 优化机制

```bash
sbatch slurm/10_shape_precision.sbatch --workload small
sbatch slurm/03_compile_fusion.sbatch --workload small
sbatch slurm/04_cuda_graphs.sbatch --workload small
sbatch slurm/05_input_pipeline.sbatch --workload small
sbatch slurm/12_allocator_lifetime.sbatch --workload small
```

只有当正确性检查与预先声明的端到端指标均通过时，才保留改动。对于实验 05，保留各变体的批次就绪间隙、H2D 事件时间、设备消费事件时间与端到端墙钟时间。这些单流组件测量是串行证据，并不是重叠的主张；使用性能分析器证明重叠。激活检查点现为训练实验 14，该实验必须在匹配状态下通过损失及所有可训练参数的梯度检查，再解释内存或计时。注意力/SDPA 实践现在是推理实验 24；这些专门实践仍在学习路径中，具有各自课程环境。

与实验 05 的串行组件分开验证完整传输路径：

```bash
sbatch slurm/19_h2d_pipeline.sbatch --mode serial --slots 2
sbatch slurm/19_h2d_pipeline.sbatch --mode pipeline --slots 2
sbatch slurm/20_d2h_pipeline.sbatch --mode serial --slots 2
sbatch slurm/20_d2h_pipeline.sbatch --mode pipeline --slots 2
```

遵循完整实验 20 指南中的中间工作进程、池化与非阻塞模式；仅比较两端无法隔离其原因。要求每个批次匹配，每个输出被恰好消费一次，最终排空完成。比较之间保持工作负载、槽位数和接收端延迟固定。使用独立短 Nsight 运行证实拷贝/计算重叠；CPU 对照或较低墙钟时间本身不能证明并发。将有界池容量与实测主机内存分开记录。合成接收端不是存储吞吐量实验。

<a name="scale-and-capstone"></a>

## 扩展与综合实验

```bash
sbatch slurm/09_capstone.sbatch --workload small
```

在一块 GPU 上运行综合实验。接受改动前保留正确性、等价工作及重复未分析计时。

<a name="tails-and-library-first-escalation"></a>

## 尾部与库优先的逐级深入

```bash
sbatch slurm/15_tail_load_balance.sbatch --workload small
sbatch slurm/16_library_first_decision.sbatch --workload small
```

区分线程束（warp）分歧、变化的线程块工作量、rank 时间偏斜和部分最终波次。拟议自定义内核必须针对在评估框架、编译器和库选项后实测的剩余热点。对已接受候选进行独立重复试验，未获得的性能分析器或 H100 证据保留待验证状态。

<a name="distributed-practice"></a>

## 分布式实践

使用 [高级实验](../../advanced-gpu-communication/COURSE.md)，在其已验证双工作节点、十六块 H100 的互连上进行放置、传输、集合通信及应用检查。遵守其实验特定验收条件；两个单 GPU TCP 工作节点无法证实互连性能。这些检查不是上述本地实验的关卡。

