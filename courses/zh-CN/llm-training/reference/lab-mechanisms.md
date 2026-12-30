> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/lab-mechanisms.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-mechanisms-and-evidence"></a>

# 实验机制与证据

<a name="lab-31-derive-the-work-before-reporting-utilization"></a>

## 实验 31：报告利用率之前推导工作量

目标：比较等价训练更新，并准确解释报告中 FLOP 分子统计的内容。[训练综合实验](../../../llm-training/labs/31_training_capstone.py) 使用小型 BF16 线性层，后接 GELU 和 FP32 损失。它比较矩阵乘法后单独添加偏置的路径与 `torch.addmm`。这是受控的优化实验，而非完整 Transformer MFU 基准测试。

<a name="follow-the-autograd-graph"></a>

### 跟踪 autograd 计算图

设输入 `X` 的形状为 `[T, H]`，权重 `W` 的形状为 `[H, H]`，输出梯度 `dY` 的形状为 `[T, H]`。乘加统计约定将一次乘法和一次加法计为两次 FLOPs。因此前向乘积 `XW` 约需 `2 × T × H²` FLOPs。训练权重需要 `dW = X.T @ dY`，这是另一次具有相同工作量的乘积。计算 `dX = dY @ W.T` 会增加第三次乘积，但仅当输入需要梯度时。

综合实验输入为固定采样数据，具有 `requires_grad=False`。权重和偏置需要梯度。因此，矩阵工作量分子为 `4 × T × H²`，而不是 `6 × T × H²`。对于 `T=16, H=8`，该值为 4096，而非 6144 FLOPs。后者将此工作负载高估了 50%。多层网络中的内部激活值通常确实需要梯度，因此盲目将两次 GEMM 的公式应用于每层同样错误。查看实际计算图。[PyTorch autograd 指南](https://docs.pytorch.org/docs/2.14/notes/autograd.html#setting-requires-grad) 解释梯度需求如何影响记录及反向执行。

| 操作 | 此处是否计入？ | 原因 |
| --- | --- | --- |
| 前向矩阵乘积 | 是 | 产生隐藏激活值 |
| 权重梯度矩阵乘积 | 是 | 权重可训练 |
| 输入梯度矩阵乘积 | 否 | 本实验的采样输入不需要梯度 |
| 偏置、GELU、损失和优化器算术 | 否；排除在分子之外 | 此刻意限定的约定只统计 GEMM |
| 完整训练步时 | 是；用于分母 | 包含实际更新操作 |

<a name="run-the-comparison"></a>

### 运行比较

1. 预测 GEMM 次数并查看源码中的输入/参数梯度标志。不要仅为了匹配公式而启用不必要的梯度。
2. 运行 [三次试验的综合实验流程](cluster-smoke-test.md)。每次试验检查损失及完整参数更新，预热两个版本，并通过交替不同进程中的版本顺序记录重复 CUDA event 计时。
3. 阅读 `minimum_step_flops`、`input_requires_grad`、`candidate_minimum_step_tflops` 和随附的核算说明。Token/s 是独立速率；它不需要峰值 FLOP 假设。
4. 仅当有公开且适用于实际 SKU/时钟约定的稠密 BF16 峰值时提供 `--peak-tflops`。不要为此稠密工作负载替换为稀疏营销峰值。如果没有峰值，则不设置利用率。
5. 将 `candidate_matmul_utilization_percent` 解读为统计的矩阵工作量除以完整步时和声明的峰值。它是仅矩阵乘法利用率的下界估计，而非完整 LLM MFU 或硬件计数器。

<a name="evidence-failure-and-review"></a>

### 证据、失败与复习

保留形状、精度、梯度标志、FLOP 表达式、峰值来源、测量边界、数值检查、分布和全部三份试验记录。使用这些字段扩展 [基准测试工作表](benchmark-record.md)。本地回归针对两种输入梯度设置分析真实 CPU autograd 操作；它证明统计逻辑，而非 BF16 H100 性能。

若利用率上升而 token/s 下降，检查工作量统计约定是否改变，或是否统计了额外重计算。若超过 100%，则在声称硬件具有超常表现之前检查单位、峰值类型、时钟假设、计时所包含的操作及重复计数。仅凭较低估计值无法识别内存、启动、输入流水线或通信瓶颈：使用性能分析器和训练阶段证据加以区分。

复习答案：分子遵循实际执行的计算图，而分母包括声明操作的完成。通用 Transformer MFU 分析必须考虑架构、活跃参数、token 数量和选定的重计算约定；这一小型综合实验不能证明通用 MFU。

<a name="interpret-diagnostics-and-capstone-evidence"></a>

## 解读诊断及综合实验的证据

Compute 捕获选择一个命名的操作，通常是矩阵内核；实验 06 选择目标归约。基线或 BF16 诊断不能表征每种反向传播、精度模式或更新。使用 Systems 查看完整调度，并保留独立的数值检查和无性能分析器计时。

实验 27 和 31 检查有限梯度，并从各自初始状态重建预期的普通 SGD 更新。综合实验拒绝缺少计时来源或使用诊断计时的情况，要求 `experiment.instrumented` 必须严格为 `false`，并检查各独立试验的硬件/软件一致性。

