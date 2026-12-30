> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/17_training_expert_parallel.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-17-trace-expert-routing-gradients-and-grouped-work"></a>

# 实验 17：跟踪专家路由、梯度与分组计算

混合专家模型训练将 token 分发到选定专家的计算中，随后必须将输出和梯度返回给正确的持有者。本实验实现范围受限的双 rank 示例，其中包含显式路由及参考对照检查。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/17_training_expert_parallel.sbatch --workload small

# Optional profiling
sbatch slurm/17_training_expert_parallel.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/17_training_expert_parallel/jobs/<JOB_ID>/result.json
```

专家并行（EP）的性能由路由、负载均衡、通信和专家算子内核共同决定。

