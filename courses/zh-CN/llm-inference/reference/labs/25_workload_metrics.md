> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/25_workload_metrics.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-25-explore-input-length-and-recurrent-operator-work"></a>

# 实验 25：探索输入长度与循环算子工作量

长输入及长输出序列对推理工作负载的不同部分施加压力，但不能将小型算子模型错误标记为语言模型。循环更新将先前的隐藏状态（步骤之间保留的中间值）送入下一次计算。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/25_workload_metrics.sbatch --workload small --concurrency 1

# Optional profiling
sbatch slurm/25_workload_metrics.sbatch --workload small --concurrency 1 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/25_workload_metrics/jobs/<JOB_ID>/result.json
```

只有明确真实边界，合成算子才有用。

