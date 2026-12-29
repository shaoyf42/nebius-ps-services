# Nebius GPU 性能工程课程 · 中文学习版

本目录是 [Nebius Performance Engineering Courses](https://nebius.github.io/nebius-ps-services/courses/) 的非官方中文翻译工作区。英文源仓库：[nebius/nebius-ps-services](https://github.com/nebius/nebius-ps-services)，此次以提交 [5adb8b4](https://github.com/nebius/nebius-ps-services/tree/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses) 为基准。中文译稿和英文原文并存，原始代码、实验数据、图表和许可证不修改。

## 课程及推荐顺序

| 顺序 | 课程 | 内容与学习目标 | 原站预计学习时长 | 英文原文 |
| --- | --- | --- | ---: | --- |
| 01 | Soperator：Slurm 与 Kubernetes | 理解资源请求、调度、任务执行与排障 | 2 小时 | [原文](../soperator/COURSE.md) |
| 02 | 共享实验指南 | 准备集群环境、运行实验、查看 Grafana 与 Nsight 数据 | 按需 | [原文](../README.md) |
| 03 | GPU 性能工具 | Slurm、Nsight、PyTorch Profiler、Grafana；区分时间线、计数器与算子摘要 | 1 小时 | [原文](../gpu-performance-tools/COURSE.md) |
| 04 | GPU 性能工程中的 PyTorch | 张量形状、数据类型、设备、视图、复制、规约及执行完成边界 | 3 小时 | [原文](../pytorch-gpu-performance-engineering/COURSE.md) |
| 05 | GPU 基础 | 理解线程、warp、调度、显存、精度与拓扑 | 21 小时 | [原文](../gpu-fundamentals/COURSE.md) |
| 06 | GPU 性能优化 | 建立基线、用剖析证据找到瓶颈、等价工作量下做单变量优化 | 44 小时 | [原文](../gpu-optimizations/COURSE.md) |
| 07 | LLM 训练 | 训练目标、正确性、内存、精度、并行与恢复 | 52 小时 | [原文](../llm-training/COURSE.md) |
| 08 | LLM 推理 | Prefill、Decode、KV Cache、批处理、延迟、吞吐、质量 | 52 小时 | [原文](../llm-inference/COURSE.md) |
| 09 | 自定义 CUDA 内核 | 映射计算、实现验证并剖析 CUDA C++ 内核，与库基线比较 | 36 小时 | [原文](../custom-cuda-kernels/COURSE.md) |
| 10 | 高级实验：多 GPU 与多节点通信优化 | NVLink、InfiniBand、集合通信、通信计算重叠、Dynamo 与 KV 传输 | 64 小时 | [原文](../advanced-gpu-communication/COURSE.md) |

原作者建议先阅读 Soperator、GPU 性能工具、PyTorch，然后学习 GPU 基础和性能优化。LLM 训练、LLM 推理和自定义 CUDA 内核是三个独立的专门方向。高级实验需要两台各配有 8 个 H100 GPU 的节点及相应通信设施；阅读课程无需立即准备集群。共享实验指南仅在实际执行实验时需要。

中文正文将分批提交；本表的英文原文链接始终可用。当前完成的是课程目录，不代表全部正文已经翻译。NVIDIA H100、CUDA、Nsight 和 Slurm 实验并不直接等同于昇腾/CANN 的实现，迁移和复现需要另行验证。

## 授权与来源

Copyright 2025 Nebius B.V.。遵循原仓库的 [Apache License 2.0](../../LICENSE)。中文版本是原文的修改（翻译），并非 Nebius 官方发布；保留原作者的版权和许可信息。技术细节以英文原文为准。
