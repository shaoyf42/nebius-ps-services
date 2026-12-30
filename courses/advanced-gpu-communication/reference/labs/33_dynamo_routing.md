> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/33_dynamo_routing.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-33-test-kv-cache-aware-request-routing"></a>

# 实验 33：测试感知 KV Cache 的请求路由

KV Cache 保存已经处理过的 token 的注意力状态。在请求复用前缀时，路由器可以将工作发送给拥有可用缓存块的工作节点。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/33_dynamo_routing.sbatch --workload small --router round-robin

# Optional profiling
sbatch slurm/33_dynamo_routing.sbatch --workload small --router round-robin --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/33_dynamo_routing/jobs/<JOB_ID>/result.json
```

说明改变了什么、哪项观察支持该机制，以及还有哪种替代解释尚未排除。

