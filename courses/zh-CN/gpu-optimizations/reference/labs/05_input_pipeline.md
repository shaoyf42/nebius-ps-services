> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-optimizations/reference/labs/05_input_pipeline.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-05-locate-waiting-in-a-dataloader-pipeline"></a>

# 实验 05：定位 DataLoader 流水线中的等待

GPU 利用率可能受下一批次准备和交付限制，而非设备计算本身。本实验针对确定性的合成样本，比较零个和四个 DataLoader 工作进程。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/05_input_pipeline.sbatch --workload small

# Optional profiling
sbatch slurm/05_input_pipeline.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/05_input_pipeline/jobs/<JOB_ID>/result.json
```

检查交付的批次之后，比较该合成数据集在零工作进程和四工作进程时的吞吐量。

