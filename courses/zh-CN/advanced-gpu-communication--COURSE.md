> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/COURSE.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。｜[中文目录版](advanced-gpu-communication/COURSE.md)

<a name="advanced-labs-multi-gpus-multi-nodes-communication-optimization"></a>

# 高级实验：多 GPU、多节点通信优化

高级实验培养诊断跨 GPU、网络适配器、集合通信及完整训练或推理工作负载的能力。
通过引导式对比和独立研究，学习量化未被重叠隐藏的通信成本，并利用正确性、测量和跟踪记录论证优化调整。

实践前请阅读 [GPU 性能工具](gpu-performance-tools/COURSE.md)。
对于完整实验路线，请完成 GPU 基础、GPU 性能优化以及相关的训练或推理基础课程，或已具备等效能力：启动 Slurm 作业、在不开启性能分析的情况下获得正确结果，并解读 GPU 时间线。
对于基础课第 12 课，从实验 02 开始，通过后再运行实验 08；阅读基础课至该课即具备本作业所需概念。
这是纯实验课程：每个指南均包含自己的讲解和实践。

实践需要两台各配备八块 H100 的工作节点，共 16 块 GPU，节点内使用 NVLink/NVSwitch，节点间使用 InfiniBand。遵循通用的[实验准备](lab-guide.md#lab-preparation)，并阅读其完成摘要。单条命令用于准备软件；这些实验用于验证互连和工作负载。完整路线从实验 01 开始，在实验 01–07 中验证布置和互连。基础课作业则在实验 08 前使用实验 02 的就绪检查。限定范围的实验支持相应范围的决策；不能据此证明生产环境中的收敛性或大模型扩展性。

如需复习张量解读，请使用 [面向 GPU 性能工程的 PyTorch](pytorch-gpu-performance-engineering/COURSE.md)，这是一门简洁的可视化课程，提供带注释的示例，无实验。

