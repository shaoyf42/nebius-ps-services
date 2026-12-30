> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/26_kv_capacity.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-26-calculate-ideal-kv-storage-for-mha-gqa-and-mqa"></a>

# 实验 26：计算 MHA、GQA 和 MQA 的理想 KV 存储容量

KV Cache 容量取决于所存储的 KV 头数，而不只是查询头数。本实验计算多头、分组查询及多查询注意力的理想存储，并验证一个小型张量分配的字节计算。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/26_kv_capacity.sbatch --workload small --sequence 4096 --concurrency 8

# Optional profiling
sbatch slurm/26_kv_capacity.sbatch --workload small --sequence 4096 --concurrency 8 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/26_kv_capacity/jobs/<JOB_ID>/result.json
```

容量计算是规划工具，而不是实测的容纳结果。

