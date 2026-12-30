> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/21_ddp_buckets.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-21-tune-real-ddp-buckets-and-communication-hooks"></a>

# 实验 21：调优真实 DDP 梯度桶与通信钩子

梯度就绪只创造了重叠机会；DDP 必须将梯度组织成桶，并按有效顺序通信。本实验展示该行为，并比较 FP32 规约与 FP16、BF16 和 PowerSGD 通信钩子。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/21_ddp_buckets.sbatch --hook allreduce --bucket-cap-mb 1 --workload small

# Optional profiling
sbatch slurm/21_ddp_buckets.sbatch --hook allreduce --bucket-cap-mb 1 --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/21_ddp_buckets/jobs/<JOB_ID>/result.json
```

利用时间线依赖关系及包含必要通信完成时间的训练步耗时解释梯度桶的选择。

