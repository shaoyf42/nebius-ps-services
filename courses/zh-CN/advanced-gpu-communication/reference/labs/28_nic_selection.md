> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/28_nic_selection.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-28-test-nccl-network-adapter-selection"></a>

# 实验 28：测试 NCCL 网络适配器选择

主机通道适配器（HCA）将工作节点连接至 InfiniBand。NCCL 根据拓扑选择可用适配器和通信路径。

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/28_nic_selection.sbatch --workload small --server-hca "$SERVER_HCA" --client-hca "$CLIENT_HCA" --hca-policy all

# Optional profiling
sbatch slurm/28_nic_selection.sbatch --workload small --server-hca "$SERVER_HCA" --client-hca "$CLIENT_HCA" --hca-policy all --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/28_nic_selection/jobs/<JOB_ID>/result.json
```

说明改变了什么、哪项观察支持该机制，以及还有哪种替代解释尚未排除。

