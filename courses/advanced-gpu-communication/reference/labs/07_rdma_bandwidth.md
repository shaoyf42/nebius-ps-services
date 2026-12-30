> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/07_rdma_bandwidth.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-07-validate-host-and-gpu-memory-over-infiniband"></a>

# 实验 07：验证 InfiniBand 上的主机与 GPU 内存

RDMA 允许 NIC 访问已注册内存，而无需 CPU 复制每个有效载荷。在本实验中，你将测量基线、检查证据，并在保持有效工作量不变的情况下改变一个控制项。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/07_rdma_bandwidth.sbatch --workload small --memory host --server-device "${SERVER_HCA:?qualified mlx5 device}" --client-device "${CLIENT_HCA:?qualified mlx5 device}"

# Optional profiling
sbatch slurm/07_rdma_bandwidth.sbatch --workload small --memory host --server-device "${SERVER_HCA:?qualified mlx5 device}" --client-device "${CLIENT_HCA:?qualified mlx5 device}" --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/07_rdma_bandwidth/jobs/<JOB_ID>/result.json
```

读取所选内存路径与 NIC 对的已验证 perftest 吞吐量；CUDA 跟踪不能测量 RDMA 物理链路带宽。

