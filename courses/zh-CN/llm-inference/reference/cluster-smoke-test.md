> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/cluster-smoke-test.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="cluster-smoke-test-runbook"></a>

# 集群冒烟测试运行手册

**硬件范围：**本地 GPU 检查使用一张完整、非 MIG 的 H100。经过验证的高级集群可以提供单 GPU 分配。分布式工作遵循高级课程独立的互连验证。

这是目标环境验证清单，而非课程执行顺序。按照[课程](../COURSE.md)的学习路线，在运行每项练习之前完成相关安全/设置门槛。分布式与可选检查用于验证这些路径，并非前面不使用它们的单 GPU 课程的先修条件。

在[实验指南](../../lab-guide.md#lab-preparation)准备好可用的实验软件后，从本课程根目录运行。检查完成摘要中影响选定实验的失败或硬件跳过。启动器会自动恢复保存的运行时；[VERSIONS.md](../VERSIONS.md) 描述其范围。准备流程在 Slurm 打开输出前创建私有日志目录。对于这些只读的本地依赖检查，选择普通实验运行时：

```bash
source tools/course_env.sh 35_inference_basics --lab
"$COURSE_PYTHON" -m pip check
python3 tools/validate_course.py
```

原始模型数据、提示词、输出、Slurm 日志、服务器日志、指标及性能剖析报告保持私有。共享汇总之前，填写[基准测试记录](benchmark-record.md)，并遵循[证据安全](evidence-security.md)。

<a name="allocation-and-artifact-identity"></a>

## 分配与制品身份

```bash
sbatch slurm/16_model_artifact_audit.sbatch --workload small
```

要求完整的非 MIG H100、计算能力 9.0、不可变的模型/分词器身份、兼容的配置与权重，以及声明的远程代码策略。区分制品解析、CPU 暂存、GPU 加载、预热和就绪。达到就绪状态不能证明请求正确性。实验 16 检查本地 H100，即使模型制品已缓存，也需要在线访问 Hub 元数据。

<a name="generation-and-cache-semantics"></a>

## 生成与缓存语义

```bash
sbatch slurm/35_inference_basics.sbatch --device cuda
sbatch slurm/08_kv_cache.sbatch --workload small
sbatch slurm/09_hf_prefill_decode.sbatch --workload small
sbatch slurm/17_sampling_semantics.sbatch --workload small
sbatch slurm/18_padding_bucketing.sbatch --workload small
sbatch slurm/23_speculative_decoding.sbatch --workload small
sbatch slurm/24_sdpa_attention.sbatch --workload small
```

实验 35 可先通过 `--device cpu` 学习，无需下载或引擎。要求声明的 token 序列、EOS/长度停止及参数保持不变。其固定表不包含注意力或 KV Cache，CPU 结果不能验证 H100 路径或服务性能。

要求缓存/非缓存路径一致且解码语义固定。实验 09 检查请求的新 token 数量、注意力掩码、缓存位置及增长的缓存长度。合成推测实验必须匹配目标模型的贪心序列，并覆盖部分拒绝、恢复及全部接受后的额外 token 路径。高接受率必须减少目标模型前向调用次数，低接受率对照必须说明为何提议开销可能消除收益。这不是真实引擎加速的证据。SDPA 比较固定掩码、形状、dtype 和正确性容差。

<a name="workload-capacity-and-scheduling-mechanics"></a>

## 工作负载、容量与调度机制

```bash
sbatch slurm/25_workload_metrics.sbatch --workload small
sbatch slurm/26_kv_capacity.sbatch --workload small
sbatch slurm/27_paged_kv.sbatch --workload small
sbatch slurm/28_continuous_batching.sbatch --workload small
sbatch slurm/29_quantization.sbatch --workload small
```

为后续实时测试活动定义 ISL/OSL、到达模式、并发度、TTFT/ITL 时间戳端点和 AIPerf 汇总约定以及输出 token。实验 25 本身度量合成投影及循环算子工作，使用批次行而非服务请求，且没有生成 token 或 TTFT/ITL。实时引擎比较之前，检查 MHA/GQA/MQA 计算、分配/循环利用不变量及调度器语义。实验 29 必须通过声明的张量误差门槛；分别检查逻辑字节数量与计时观测。真实驻留内存节约、服务延迟与模型质量需要经验证的引擎实验；更小的权重本身不能证明服务更快。

实验 36 是独立的本地策略门槛，无 GPU 或服务引擎要求：

```bash
"$COURSE_PYTHON" labs/36_kv_tiering.py --storage-gbps 2 --output-dir results/tiering-fast
"$COURSE_PYTHON" labs/36_kv_tiering.py --storage-gbps 0.2 --output-dir results/tiering-slow
```

固定到达序列与容量。利用完整指南的重启及修订版本控制，验证 TTL 过期、LRU 降级、命名空间隔离与恢复/重计算决策。分别记录建模的前台及写入成本。建模命中与假设带宽均不能证明真实 KV 持久化、GPUDirect Storage 激活、TTFT 或存储性能。

<a name="one-gpu-serving-and-streaming"></a>

## 单 GPU 服务与流式传输

```bash
sbatch slurm/10_vllm_offline.sbatch --workload small
sbatch slurm/11_serving_client.sbatch
sbatch slurm/15_streaming_client.sbatch
sbatch slurm/20_prefix_cache_client.sbatch
```

使用启动器文档规定的模型及不可变修订版本输入。将冷启动与稳态区分开。离线 vLLM 必须汇总所有实测请求、提示词和输出 token，以及完整测量窗口的吞吐量。服务启动器保留 Prometheus 快照与请求失败情况。对于前缀 A/B，在实验声明的 0.8–1.2 中位数数量比之内比较提示词 token 请求组，并报告实际比值。检查缓存查询/命中，而非假定可见的重复文本保证复用。流式数据块不一定与模型 token 一一对应。

<a name="engine-qualification-and-causal-report"></a>

## 引擎验证与因果报告

检查专用启动器选项，提交入门级 AIPerf 比较，并运行本地综合项目试验：

```bash
bash slurm/30_engine_profile.sbatch --experiment trtllm --help
sbatch slurm/15_streaming_client.sbatch --experiment aiperf --workload small
bash slurm/dynamo_disaggregated_preflight.sbatch --help
bash slurm/33_speculative_engine_client.sbatch --help
sbatch slurm/32_inference_capstone.sbatch --experiment trials --workload small
```

实验 30 负责 TensorRT-LLM/Triton 性能剖析；实验 15 的 `--experiment aiperf` 路径负责第 7 课的入门级 AIPerf 比较。上面的提交在回环接口启动固定的默认模型，运行有界流式配置，并停止服务器。它需要准备好的服务运行时。默认实验 15 提交使用提供的流式客户端。单独的 Dynamo 预检查有条件的验证情况。真实引擎推测解码是可选项目，需要兼容的目标/草稿制品。Dynamo 分离仍是高级练习，要求容量、传输及路由先修条件。

保留三次独立注意力综合实验记录，包含匹配的形状、数值检查、计时分布、内存观测及由性能剖析支持的解释。对于另行验证的服务测试活动，还需保留吞吐量/延迟曲线、队列/KV/抢占证据、错误及质量检查。保留被拒绝的假设并均衡基线/候选试验顺序。将不受支持的引擎或拓扑门槛记录为待完成项，而不是用模拟或 CPU 机制替代实时服务证明。

<a name="distributed-practice"></a>

## 分布式实践

使用[高级实验](../../advanced-gpu-communication/COURSE.md)在经过验证的双工作节点、16 张 H100 互连上进行部署、传输、集合通信及应用检查。遵守其实验特定的验收标准；两个单 GPU TCP 工作节点不能证明互连性能。这些检查不是上述本地实验的门槛。

