> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/advanced-gpu-communication/reference/cluster-smoke-test.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="advanced-cluster-readiness"></a>

# 高级集群就绪检查

在专用的双工作节点、每节点八块 H100 的集群上完成[实验准备](../../lab-guide.md#lab-preparation)，并检查完成摘要中是否有影响所选实验的失败或硬件跳过记录。验证是前置关卡，而非优化。检查每个作业的退出状态及完整产物；提交作业并不等于通过此关卡。

对于基础课第 12 课作业，请阅读至该课，运行实验 02，并在实验 08 前验证其布置和正确性。此作业无需优化课、专项课程、实验 01 或实验 03–07。两个实验都预留 16 块 GPU，并在每个工作节点使用一个参与 rank；所提供的启动器分别执行互连检查。

对于完整高级路线，按以下顺序开始验证：

```bash
sbatch slurm/01_fabric_topology.sbatch --workload small
sbatch slurm/02_collective_readiness.sbatch --workload small
sbatch slurm/03_training_readiness.sbatch --workload small
sbatch slurm/04_inference_readiness.sbatch --workload small
sbatch slurm/05_transport_readiness.sbatch --workload small
```

两个入口均要求完整的非 MIG H100 设备、节点内 NVLink/NVSwitch、活跃的 InfiniBand 以及文档所述的正确性检查。实验 01 要求 16 个不同 rank；机制实验预检查要求两个参与 rank 位于不同工作节点。请集群所有者独立验证 NVSwitch/Fabric Manager 以及驱动注册的就绪状态。NCCL 初始化并不能证明支持每条预期传输路径或所有后续工作负载。

厂商实验之前，请记录确切的运行时及二进制文件身份并运行其小型配置。必须打开一个有效 Systems 报告、一个独立的 Compute 报告以及设置仪表盘。分别记录厂商环境、计数器权限、实时传输及模型运行状态；任何未通过的关卡均保持待验证。

