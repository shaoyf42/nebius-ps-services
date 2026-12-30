> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/soperator/RESOURCES.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="official-references"></a>

# 官方参考资料

<a name="slurm-concepts-and-execution"></a>

## Slurm 概念与执行

1. [SchedMD：Slurm 概览](https://slurm.schedmd.com/overview.html)
2. [SchedMD：用户快速入门指南](https://slurm.schedmd.com/quickstart.html)
3. [SchedMD：sbatch](https://slurm.schedmd.com/sbatch.html)
4. [SchedMD：salloc](https://slurm.schedmd.com/salloc.html)
5. [SchedMD：srun](https://slurm.schedmd.com/srun.html)
6. [SchedMD：CPU 管理](https://slurm.schedmd.com/cpu_management.html)
7. [SchedMD：GPU 和通用资源调度](https://slurm.schedmd.com/gres.html)
8. [SchedMD：slurmstepd](https://slurm.schedmd.com/slurmstepd.html)

<a name="slurm-inspection-and-lifecycle"></a>

## Slurm 检查与生命周期

1. [SchedMD：sinfo](https://slurm.schedmd.com/sinfo.html)
2. [SchedMD：squeue](https://slurm.schedmd.com/squeue.html)
3. [SchedMD：scontrol](https://slurm.schedmd.com/scontrol.html)
4. [SchedMD：sstat](https://slurm.schedmd.com/sstat.html)
5. [SchedMD：sacct](https://slurm.schedmd.com/sacct.html)
6. [SchedMD：scancel](https://slurm.schedmd.com/scancel.html)
7. [SchedMD：作业状态码](https://slurm.schedmd.com/job_state_codes.html)
8. [SchedMD：作业原因码](https://slurm.schedmd.com/job_reason_codes.html)
9. [SchedMD：作业退出码](https://slurm.schedmd.com/job_exit_code.html)
10. [SchedMD：作业数组](https://slurm.schedmd.com/job_array.html)

<a name="soperator-and-distributed-launch"></a>

## Soperator 与分布式启动

1. [Kubernetes：容器资源请求、限制和节点可分配容量](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)
2. [Nebius Solutions Library：Soperator 系统资源预留策略](https://github.com/nebius/nebius-solutions-library/blob/400d53abbcc7daa5553216aab1f0973ac40cb406/soperator/modules/available_resources/reserve.tf)
3. [Nebius：Soperator 仓库](https://github.com/nebius/soperator)
4. [Nebius：Soperator 4.1.8 架构](https://github.com/nebius/soperator/blob/4.1.8/docs/architecture.md)
5. [Nebius：SlurmCluster 和 SlurmNodes 类型，4.1.8](https://github.com/nebius/soperator/blob/4.1.8/api/v1/slurmcluster_types.go)
6. [Nebius：工作节点 NodeSet 类型，4.1.8](https://github.com/nebius/soperator/blob/4.1.8/api/v1alpha1/nodeset_types.go)
7. [Nebius：Slurm 服务 chart 配置，4.1.8](https://github.com/nebius/soperator/blob/4.1.8/helm/slurm-cluster/values.yaml)
8. [Nebius：工作节点 NodeSet chart 配置，4.1.8](https://github.com/nebius/soperator/blob/4.1.8/helm/nodesets/values.yaml)
9. [Nebius：控制器 jail 挂载，4.1.8](https://github.com/nebius/soperator/blob/4.1.8/internal/render/controller/container.go)
10. [Nebius：控制器共享用户和 Slurm 配置，4.1.8](https://github.com/nebius/soperator/blob/4.1.8/images/controller/slurmctld_entrypoint.sh)
11. [PyTorch：torchrun 文档和实现](https://github.com/pytorch/pytorch/blob/main/torch/distributed/run.py)

