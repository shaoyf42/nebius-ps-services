> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/30_megatron_overlap.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-30-overlap-megatron-gradient-communication"></a>

# 实验 30：重叠 Megatron 梯度通信

Megatron Bridge 将模型配置与 Megatron 分布式训练连接起来。在后续反向传播计算仍在运行时，梯度通信即可开始。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/30_megatron_overlap.sbatch --workload small --overlap off --reference "$TRAINING_REFERENCE"

# Optional profiling
sbatch slurm/30_megatron_overlap.sbatch --workload small --overlap off --reference "$TRAINING_REFERENCE" --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/30_megatron_overlap/jobs/<JOB_ID>/result.json
```

说明改变了什么、哪项观察支持该机制，以及还有哪种替代解释尚未排除。

