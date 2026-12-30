# Nebius GPU 性能工程课程 · 中文学习版

[原始站点](https://nebius.github.io/nebius-ps-services/courses/) · [英文源仓库](https://github.com/nebius/nebius-ps-services) · [原始提交](https://github.com/nebius/nebius-ps-services/tree/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses)

非官方简体中文译本。英文课程与原有代码、图表、实验数据仍保留在原路径。此目录仅收录翻译文档，不修改原有实验逻辑；尚未运行 GPU 实验或验证 CANN 迁移。技术细节以英文原文为准。

本次共提交 211 份学习文档，原始发布审查内部记录、工具源码及图片内英文保持原样。

[下载完整 Markdown 中文课程包](nebius-courses-zh-CN-structured.zip)（解压至仓库根目录，保留英文原有资源）。

## 学习顺序

先阅读 Soperator、GPU 性能工具、PyTorch，再学习 GPU 基础、性能优化；LLM 训练、LLM 推理和自定义 CUDA 内核可独立选择，高级通信实验需要专门硬件环境。

| 课程 | 中文正文 | 大纲 | 术语表 | 实验指南 / 补充材料 | 英文原文 |
| --- | --- | --- | --- | --- | --- |
| Soperator：Slurm 与 Kubernetes | [阅读正文](soperator/COURSE.md) | [大纲](soperator/SYLLABUS.md) | [术语表](soperator/GLOSSARY.md) | [下一步](soperator/NEXT-STEPS.md) | [原文](../soperator/COURSE.md) |
| GPU 性能工具 | [阅读正文](gpu-performance-tools/COURSE.md) | [大纲](gpu-performance-tools/SYLLABUS.md) | [术语表](gpu-performance-tools/GLOSSARY.md) | [下一步](gpu-performance-tools/NEXT-STEPS.md) | [原文](../gpu-performance-tools/COURSE.md) |
| GPU 性能工程中的 PyTorch | [阅读正文](pytorch-gpu-performance-engineering/COURSE.md) | [大纲](pytorch-gpu-performance-engineering/SYLLABUS.md) | [术语表](pytorch-gpu-performance-engineering/GLOSSARY.md) | [下一步](pytorch-gpu-performance-engineering/NEXT-STEPS.md) | [原文](../pytorch-gpu-performance-engineering/COURSE.md) |
| GPU 基础 | [阅读正文](gpu-fundamentals/COURSE.md) | [大纲](gpu-fundamentals/SYLLABUS.md) | [术语表](gpu-fundamentals/GLOSSARY.md) | [11 个实验](gpu-fundamentals/LABS.md) | [原文](../gpu-fundamentals/COURSE.md) |
| GPU 性能优化 | [阅读正文](gpu-optimizations/COURSE.md) | [大纲](gpu-optimizations/SYLLABUS.md) | [术语表](gpu-optimizations/GLOSSARY.md) | [14 个实验](gpu-optimizations/LABS.md) | [原文](../gpu-optimizations/COURSE.md) |
| LLM 训练 | [阅读正文](llm-training/COURSE.md) | [大纲](llm-training/SYLLABUS.md) | [术语表](llm-training/GLOSSARY.md) | [16 个实验](llm-training/LABS.md) | [原文](../llm-training/COURSE.md) |
| LLM 推理 | [阅读正文](llm-inference/COURSE.md) | [大纲](llm-inference/SYLLABUS.md) | [术语表](llm-inference/GLOSSARY.md) | [22 个实验](llm-inference/LABS.md) | [原文](../llm-inference/COURSE.md) |
| 自定义 CUDA 内核 | [阅读正文](custom-cuda-kernels/COURSE.md) | [大纲](custom-cuda-kernels/SYLLABUS.md) | [术语表](custom-cuda-kernels/GLOSSARY.md) | [13 个实验](custom-cuda-kernels/LABS.md) | [原文](../custom-cuda-kernels/COURSE.md) |
| 高级实验：多 GPU 与多节点通信优化 | [阅读正文](advanced-gpu-communication/COURSE.md) | [大纲](advanced-gpu-communication/SYLLABUS.md) | [术语表](advanced-gpu-communication/GLOSSARY.md) | [34 个实验](advanced-gpu-communication/LABS.md) | [原文](../advanced-gpu-communication/COURSE.md) |

## 共享实验指南

[实验环境准备、作业提交和结果查看](lab-guide.md)；[英文原文](../README.md)。

## 版权与许可

Copyright 2025 Nebius B.V.；遵循原仓库的 [Apache License 2.0](../../LICENSE)。翻译是对原文进行的修改，非 Nebius 官方版本。
