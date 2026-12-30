> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/29_nixl_transfer.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-29-measure-nixl-gpu-transfer-progress"></a>

# 实验 29：测量 NIXL GPU 传输推进过程

NVIDIA Inference Xfer Library（NIXL）使用传输后端在内存区域之间移动数据。推进线程独立于调用线程推进传输工作。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/29_nixl_transfer.sbatch --workload small --progress-thread off

# Optional profiling
sbatch slurm/29_nixl_transfer.sbatch --workload small --progress-thread off --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/29_nixl_transfer/jobs/<JOB_ID>/result.json
```

说明改变了什么、哪项观察支持该机制，以及还有哪种替代解释尚未排除。

