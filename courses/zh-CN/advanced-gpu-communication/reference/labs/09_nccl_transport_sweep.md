> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/labs/09_nccl_transport_sweep.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-09-measure-a-two-node-nccl-message-size-curve"></a>

# 实验 09：测量双节点 NCCL 的消息大小性能曲线

通信问题对极小同步消息与大型张量的影响可能不同。本实验提供一种受控方法，让你在研究完整训练步之前观察该差异。

<a name="diagram"></a>

## 示意图

![解读 AllReduce 示例结果](../../../../advanced-gpu-communication/reference/diagrams/09_nccl_transport_sweep-all-reduce-result-units.svg)

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/09_nccl_transport_sweep.sbatch --max-bytes 1048576 --workload small

# Optional profiling
sbatch slurm/09_nccl_transport_sweep.sbatch --max-bytes 1048576 --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/09_nccl_transport_sweep/jobs/<JOB_ID>/result.json
```

现在你拥有可复用的实验结构：固定工作量、证明所选路径、在创建通信器前改变一个选项、检查输出并比较分布。

