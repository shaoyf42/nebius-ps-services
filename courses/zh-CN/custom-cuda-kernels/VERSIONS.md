> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/VERSIONS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="version-qualification"></a>

# 版本验证

<a name="completed-prepared-environment-runs"></a>

## 已完成的预配置环境运行

全部 13 个实践实验在预配置的 NVIDIA H200 集群上完成了 `small` 和 `large` 两种配置（26 个验证过的导出结果）。有关证据范围与限制，请参阅 [实验结果](../../custom-cuda-kernels/reference/lab-results) 和 [目录验证记录](../../docs/profiling-validation.md)。

实验 13 记录了计算能力 `9.0` 上的 CUDA 运行时和驱动 API 版本 `13030`。这些字段标识观察到的运行时/API，而非编译器、CMake 版本或经过验证的开发镜像摘要。

观察到的性能分析器 CLI/查看器配套版本为 Nsight Systems `2026.4.1` 和 Nsight Compute `2026.2.1`；调度器报告 Slurm `25.11.3`。这些运行验证的是预配置环境中记录的实验，并不能证明从零安装、每个可选拓展或 H100 性能。

<a name="h100-target-and-installation-candidates"></a>

## H100 目标与候选安装

以下目标和待完成检查描述 H100 教学环境。请将其与上面完成的 H200 证据分开。

| 组件 | 课程目标 | 证据状态 |
| --- | --- | --- |
| C++ 语言 | C++20 | 已建立源代码契约 |
| CUDA 工具包 | 受管理的原生 CUDA 13.3.0 | 归档文件校验和固定；H100 激活待验证 |
| 必需架构 | SM90 | 编译与运行时待验证 |
| 实验 10 架构 | SM90a | 单独准备；激活待验证 |
| CMake | 当前与环境/工具包兼容的版本 | Linux 目标环境配置待验证 |
| CUB 和 cuBLAS | 由工具包提供 | 构建/运行时待验证 |
| CUTLASS | 必需实验 09 的 4.6.1 源码契约 | 精确源码检出、CUDA 构建和 H100 运行时验证待完成 |
| GPU | 一张完整的非 MIG H100 | 实际运行验证待完成 |

在配置通过相关目标检查之前，不要将原生工具包/构建标识或 CUTLASS 修订版本描述为已验证。可选教学容器也需要独立的不可变镜像标识。将未测试的配置标记为候选。仅报告在声明环境中实际执行的检查所得编译器结果、Sanitizer 结果与加速比。

<a name="shared-profiling-qualification"></a>

## 共享性能分析验证

使用 [实验指南](../lab-guide.md#lab-preparation) 的准备流程与集群管理的性能分析路线。为每次运行记录匹配的 CLI/查看器标识。安装不能证明驱动程序、任一 worker、所选原生运行时或可选容器及硬件计数器访问受到验证；这些声明需要相关探测程序和报告检查。保留上面已有 AI 运行时标识；替换性能分析器并不授权修改这些环境或添加采集器和指标数据库。

已准备的 H200 运行时与适用的实际性能分析器捕获结果记录如上。本次工作没有重新运行完整的基础设施安装程序，也没有验证 H100 目标。

<a name="advanced-fabric-qualification"></a>

## 进阶互连网络验证

文档中的基础目标使用两个各带一张 H100 的 worker；所有分布式 GPU 实验现已归属于独立的双节点各八张 H100 路线。八/十六 rank 启动器要求禁用 MIG 的完整设备、NVLink 对等路径和活跃 InfiniBand。物理拓扑检查不能替代 Fabric Manager 健康状态、MPI/NCCL 兼容性或 GPUDirect 注册验证。这些源码改动不声称实际验证了 16 张 H100。

进阶课程负责这些互连网络实验及选定的原生工具依赖。使用实验指南进行准备，保留组件构建回执，并在接受比较之前验证两节点上的同一运行时。

