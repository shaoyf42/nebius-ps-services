> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/06_nvlink_bandwidth.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-06-compare-copy-engines-and-sm-peer-traffic"></a>

# 实验 06：比较复制引擎和 SM 的对等通信流量

NVLink 承载 GPU 间的对等通信流量；NVSwitch 连接此工作节点内的八块 GPU。在本实验中，你将测量基线、检查证据，并在保持有效工作量不变的情况下改变一个控制项。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/06_nvlink_bandwidth.sbatch --workload small --engine ce

# Optional profiling
sbatch slurm/06_nvlink_bandwidth.sbatch --workload small --engine ce --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/06_nvlink_bandwidth/jobs/<JOB_ID>/result.json
```

检查全部 56 条有向对等路径，并在此次单节点复制引擎或 SM 复制实验的范围内解释带宽。

