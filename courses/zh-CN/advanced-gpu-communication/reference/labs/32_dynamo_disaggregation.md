> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/32_dynamo_disaggregation.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-32-compare-aggregated-and-disaggregated-dynamo-serving"></a>

# 实验 32：比较 Dynamo 的聚合式与分离式服务

Prefill（预填充）处理输入 token 并创建 KV Cache；Decode（解码）利用该缓存反复生成新 token。NVIDIA Dynamo 可将这些阶段布置在不同工作节点，并通过 NIXL 传输缓存数据。

<a name="diagram"></a>

## 示意图

![保持 16 块 GPU，仅改变阶段布置](../../../../advanced-gpu-communication/reference/diagrams/dynamo-placement.svg)

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/32_dynamo_disaggregation.sbatch --workload small --layout aggregated

# Optional profiling
sbatch slurm/32_dynamo_disaggregation.sbatch --workload small --layout aggregated --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/32_dynamo_disaggregation/jobs/<JOB_ID>/result.json
```

说明改变了什么、哪项观察支持该机制，以及还有哪种替代解释尚未排除。

