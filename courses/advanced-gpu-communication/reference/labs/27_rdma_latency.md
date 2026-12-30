> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/27_rdma_latency.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-27-measure-gpu-memory-rdma-read-completion-latency"></a>

# 实验 27：测量 GPU 内存的 RDMA 读操作完成延迟

远程直接内存访问（RDMA）允许网络适配器访问已注册内存，无需远端 CPU 逐条复制消息。本实验测量可靠连接（RC）RDMA 读操作的完成延迟。

<a name="run"></a>

## 运行

从主机内存开始，然后将 `--memory host` 替换为已验证的 `--memory cuda-dmabuf` 或 `--memory cuda-peermem` 路径。比较相同的工作负载与有效载荷大小，以隔离内存路径的影响。

```bash
# Normal execution
sbatch slurm/27_rdma_latency.sbatch --workload small --server-device "$SERVER_HCA" --client-device "$CLIENT_HCA" --memory host

# Optional profiling
sbatch slurm/27_rdma_latency.sbatch --workload small --server-device "$SERVER_HCA" --client-device "$CLIENT_HCA" --memory host --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/27_rdma_latency/jobs/<JOB_ID>/result.json
```

说明改变了什么、哪项观察支持该机制，以及还有哪种替代解释尚未排除。

