> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-training/reference/labs/25_sequence_packing.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-25-pack-variable-length-examples-without-crossing-boundaries"></a>

# 实验 25：打包变长样本而不跨越边界

填充预留可能不贡献有效训练目标的位置，而打包可以将多个短样本放入一行固定容量的存储中。本实验构造打包方案及确保边界正确的因果掩码。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/25_sequence_packing.sbatch --workload small --capacity 256

# Optional profiling
sbatch slurm/25_sequence_packing.sbatch --workload small --capacity 256 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/25_sequence_packing/jobs/<JOB_ID>/result.json
```

打包改变数据布局，并要求明确的语义边界。

