> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/34_serving_goodput.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-34-tune-serving-goodput-under-latency-objectives"></a>

# 实验 34：在延迟目标约束下调优服务有效吞吐量

Goodput（有效吞吐量）指成功完成且满足所声明服务级别目标的请求速率。服务器可能提高原始吞吐量，却违反延迟限制。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/34_serving_goodput.sbatch --workload small --concurrency 8

# Optional profiling
sbatch slurm/34_serving_goodput.sbatch --workload small --concurrency 8 --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/34_serving_goodput/jobs/<JOB_ID>/result.json
```

说明改变了什么、哪项观察支持该机制，以及还有哪种替代解释尚未排除。

