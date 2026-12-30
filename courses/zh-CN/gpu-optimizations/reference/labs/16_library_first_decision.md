> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/16_library_first_decision.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-16-custom-kernel-decision-making"></a>

# 实验 16：自定义内核决策

在维护自定义 GPU 代码之前，检查受支持的框架或库原语是否已能高效表达该计算。本实验比较组合矩阵表达式与维护中的 PyTorch 原语。

<a name="diagram"></a>

## 图示

![优化保留或拒绝决策](../../../../gpu-optimizations/reference/diagrams/optimization-keep-or-reject-decision.svg)

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/16_library_first_decision.sbatch --workload small

# Optional profiling
sbatch slurm/16_library_first_decision.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/16_library_first_decision/jobs/<JOB_ID>/result.json
```

交付成果是在框架组合、库原语、编译与自定义实现之间做出的有据可依的选择。

