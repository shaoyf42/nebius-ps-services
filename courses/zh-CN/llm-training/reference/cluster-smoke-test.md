> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/cluster-smoke-test.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="cluster-smoke-test-runbook"></a>

# 集群冒烟测试运行手册

**硬件范围：** 本地 GPU 检查使用一块完整、非 MIG 的 H100。经过资格验证的高级集群可以分配一块 GPU。分布式工作按照高级课程单独的高速互连资格验证进行。

这是目标环境的资格验证清单，而非课程执行顺序。遵循 [课程](../COURSE.md) 学习路线，并在运行前完成各练习相应的安全/准备验收门槛。分布式及可选检查用于验证相应路径；不是此前未使用这些路径的单 GPU 课程的先修条件。

在 [实验指南](../../lab-guide.md#lab-preparation) 准备好可用实验软件后，从本课程根目录运行。检查完成摘要中影响选定实验的失败或硬件跳过情况。启动器自动恢复保存的运行时；[VERSIONS.md](../VERSIONS.md) 描述其范围。准备过程在 Slurm 打开输出之前创建私有日志目录。针对这些只读本地依赖检查，选择普通实验运行时：

```bash
source tools/course_env.sh 01_tiny_transformer_train --lab
"$COURSE_PYTHON" -m pip check
python3 tools/validate_course.py
```

原始日志、检查点、追踪及结果 JSON 保持私有。使用 [evidence-security.md](evidence-security.md) 准备经过单独审查的聚合报告。

<a name="causal-objective-and-one-gpu-correctness"></a>

## 因果目标及单 GPU 正确性

```bash
sbatch slurm/32_learning_basics.sbatch --device cuda
sbatch slurm/13_loss_masking.sbatch --workload small
sbatch slurm/01_tiny_transformer_train.sbatch --workload small
sbatch slurm/02_gradient_accumulation.sbatch --workload small
sbatch slurm/14_activation_checkpointing.sbatch --workload small
sbatch slurm/21_mixed_precision_training.sbatch --workload small
```

实验 32 可先在本地使用 `--device cpu` 学习。要求学习得到的权重接近 2、留出预测接近 6，并且推理期间参数不变。该 CPU 结果不能验证这里显式执行的 CUDA 运行，也不能解释计时或语言质量。

发现无效掩码、非有限梯度、任何可训练参数缺失梯度或更新比较失败时停止。实验 01 报告非零有限梯度范数、被追踪参数的更新增量、基线内存分配和计时区间内的增量峰值分配。实验 21 在明确的精度容差下比较相同状态产生的损失、梯度和更新。

实验 01 检查每个可训练参数的梯度是否存在，但只测量第一个被追踪参数的更新增量。这并非全部参数的更新等价性测试。

实验 14 比较不使用检查点、交替块使用检查点和所有块使用检查点的情况。损失及各可训练参数梯度（包含 token 和位置嵌入权重）必须在 BF16 rtol 0.01 和 atol 0.01 下相符。其输入为整数 token ID：没有可供比较的连续输入梯度。独立检查损失及每个可训练参数的梯度；其中一项相符不能证明另一项正确。

<a name="adaptation-and-reward-guided-objectives"></a>

## 适配及奖励引导的目标

```bash
sbatch slurm/05_lora_sft.sbatch --workload small
sbatch slurm/06_grpo_objective.sbatch --workload small
sbatch slurm/07_grpo_trainer.sbatch --workload small
```

使用外部模型的练习需要固定版本且获准的工件。检查可训练状态、标签/回复边界、奖励方差和有限更新。微型运行展示目标和实现，但不能证明留出数据上的模型质量或生产训练效率。

<a name="precision-resume-and-data-efficiency"></a>

## 精度、恢复及数据效率

```bash
sbatch slurm/24_checkpoint_resume.sbatch --workload small
sbatch slurm/25_sequence_packing.sbatch --workload small
sbatch slurm/26_input_pipeline.sbatch --workload small
sbatch slurm/27_fused_graph_trace.sbatch --workload small
```

恢复必须在声明的确定性契约下重现下一批数据和更新。实验 25 验证打包容量和注意力边界机制；不执行打包后的模型损失。声称保持有效 token 损失或实现打包训练吞吐量前，需增加相应的模型/标签参考。更快的加载器必须保持样本完整性；计算图和融合实验保留无性能分析器的计时及捕获/编译成本。

只有在兼容的 Transformer Engine 构建产物和配方已在获准环境中通过验证之后，才运行有条件的 FP8 验收：

```bash
sbatch slurm/22_transformer_engine_fp8.sbatch --workload small
```

记录实际解析出的版本及配方。在计时之前和之后采集预热的延迟缩放样本，要求每个输出和梯度的相对 L2 误差样本均保持在声明的阈值内。实验默认阈值为输出 0.2、梯度 0.3；明确记录任何配方专用变更。这些 FP8 阈值不是实验 14 采用的 BF16 allclose 容差。缺少依赖时，该扩展保持待完成状态。

<a name="profiler-and-causal-capstone"></a>

## 性能分析器与因果综合实验

```bash
sbatch slurm/30_training_profiler.sbatch --workload small
sbatch slurm/31_training_capstone.sbatch --experiment trials --workload small
```

保留全部三次新进程的综合实验记录，并确认启动器交替切换候选方案顺序。将性能分析与验收计时分开；报告各实验实际时间和内存字段以及一个被拒绝的假设。实验 30 是性能分析器练习。实验 31 测量单 GPU 线性更新、逻辑行/token 吞吐量及内存峰值；其可选利用率使用仅矩阵乘法的 FLOP 分子，而非完整模型 MFU。通信测量属于独立的分布式实验。待完成的环境或 H100 验收门槛绝不能视为已通过。

<a name="distributed-practice"></a>

## 分布式实践

使用 [高级实验](../../advanced-gpu-communication/COURSE.md) 在其通过资格验证的双 worker、16 块 H100 高速互连环境中执行放置、传输、集合通信和应用检查。遵循各实验的验收标准；两个单 GPU TCP worker 不能证明高速互连性能。这些检查并非上述本地实验的验收门槛。

