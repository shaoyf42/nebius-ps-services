> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/README.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="llm-inference"></a>

# 大语言模型推理（LLM Inference）

[阅读课程](COURSE.md) · 预计指导学习时间：**52 小时**。

跟踪一个请求从模型制品和 token 到生成、缓存使用及服务的全过程。先学习 GPU 基础与 GPU 性能优化。使用 [GPU 性能工具](../gpu-performance-tools/COURSE.md) 进行性能剖析，使用 [面向 GPU 性能工程的 PyTorch](../pytorch-gpu-performance-engineering/COURSE.md) 复习张量阅读。

<a name="learning-route"></a>

## 学习路线

审计制品、跟踪生成与采样、估算缓存容量，再定义工作负载。先学习引擎就绪状态与客户端指标，再比较调度、量化或推测解码。

- 从实验 35 无需下载的 CPU 生成练习开始：
  在机制运行时中执行 `"$COURSE_PYTHON" labs/35_inference_basics.py --device cpu`。
- 第 5 课后，固定模型、采样约定、缓存估算和工作负载。
- 第 7 课后，区分客户端延迟与模型前向计算时间；在策略比较前，通过实验 15 的 `--experiment aiperf` 路径尝试入门级 [AIPerf 配置](reference/cluster-smoke-test.md)。
- 每次只改变调度、后端或精度中的一项。CPU 缓存模型与机制实验无法证明真实服务性能。

<a name="before-the-first-lab"></a>

## 首次实验之前

完成[实验指南](../lab-guide.md#lab-preparation)，检查[版本与环境](VERSIONS.md)。在一张完整 H100 上使用获准的运行时；经过验证的高级集群同样可以提供单 GPU 分配。

机制实验示例：在第 2 课及[实验 16 的制品审计](reference/labs/16_model_artifact_audit.md)之后，从本课程目录遵循[实验 09](reference/labs/09_hf_prefill_decode.md)：

```bash
sbatch slurm/09_hf_prefill_decode.sbatch --workload small
```

即使制品已缓存，实验 16 也需要在线访问 Hub 元数据。将该例外与其他离线运行区分开。

<a name="serving-runtime-preparation"></a>

## 服务运行时准备

机制实验使用 `requirements-mechanics.txt`；轻量级客户端使用 `requirements-serving.txt`。原生 vLLM 与 AIPerf 使用独立准备的环境和匹配厂商要求的依赖项。实验指南中的单个安装命令会准备这些环境及其声明的模型制品，包括实验 33 的较大目标模型。任务会自动恢复已保存的运行时和私有缓存。

TensorRT-LLM/Triton 和 Dynamo 练习为可选项目，其依赖项包括在默认准备流程中。准备好的制品仍需要各自的就绪状态、响应正确性和 GPU 检查；准备流程并不会构建 GPU 引擎或验证服务性能。

原生 Nsight Systems 服务捕获会等待服务器正常关闭并导出报告。如果 900 秒看门狗超时，即使服务器在停止过程中写入报告，任务仍然失败。当捕获关闭失败时，检查服务器日志及其对应的 `.watchdog` 文件。

<a name="completion"></a>

## 完成要求

将机制与服务证据区分开。使用实验 32 的试验实验，执行至少三次等效工作量且不进行性能剖析的运行，并做出质量/延迟/内存决策。独立验证真实引擎。第 17 课的高级实验 25 比较合成循环投影，并非完整模型服务器或流水线并行布局。分布式服务属于[高级实验](../advanced-gpu-communication/COURSE.md)课程；可选的真实模型及 Dynamo 实验不是核心课程完成的门槛。

完成核心路线后，使用[下一步](NEXT-STEPS.md)进行可选阅读。

<a name="reference-guides"></a>

## 参考指南

- [版本与环境](VERSIONS.md)：运行时身份与验证范围限制。
- [就绪检查](reference/cluster-smoke-test.md)：解释结果之前的检查。
- [实验机制与证据](reference/lab-mechanisms.md)：示例解读与范围。
- [基准测试工作表](reference/benchmark-record.md)：比较等效工作。
- [证据与隐私](reference/evidence-security.md)：私下保留原始结果，共享脱敏摘要。
- [术语表](GLOSSARY.md)：课程中使用的术语。

