> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/labs/12_capstone.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-12-assemble-a-kernel-acceptance-report"></a>

# 实验 12：汇编内核验收报告

只有理解正确性、内存安全、性能机制和应用影响后，自定义内核才准备就绪。本综合实验提供双内核仿射变换加 tanh 的基线，以及输入匹配的融合候选方案。

<a name="run"></a>

## 运行

下方普通命令运行一次内核比较。若需三次平衡顺序的新进程试验，在普通提交中将 `--variant-order baseline-first` 替换为 `--experiment trials`。提供的实验没有实现应用集成，也未对其计时。

```bash
# Normal execution
sbatch slurm/12_capstone.sbatch --workload small --variant-order baseline-first

# Optional profiling
sbatch slurm/12_capstone.sbatch --workload small --variant-order baseline-first --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/12_capstone/jobs/<JOB_ID>/result.json
```

交付参考契约、构建标识、正确性/Sanitizer 结果、全部计时试验、机制及剩余集成限制。

