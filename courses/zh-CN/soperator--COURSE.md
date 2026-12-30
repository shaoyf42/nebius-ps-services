> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/soperator/COURSE.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。｜[中文目录版](soperator/COURSE.md)

<a name="soperator-a-nebius-slurm-cluster-running-on-kubernetes"></a>

# Soperator：在 Kubernetes 上运行的 Nebius Slurm 集群

Slurm 调度集群作业，Soperator 在 Kubernetes 上维护 Slurm。本课程共有六课，介绍如何申请资源、选择批处理或交互式执行方式，以及如何从提交作业追踪到日志和完成状态。

你需要基本 Linux shell 知识，并了解 CPU 与 GPU。本课程从基本原理介绍 Slurm 和 Kubernetes。可以顺序阅读，也可以根据各课目标确认自己的准备程度。这是后续 GPU 课程 Slurm 实验的基础。

阅读示例和回答问题不需要集群访问权限或环境配置。若以后要运行示例，应使用已获授权集群的登录节点，并遵守该集群的分区、账户及资源限制。

<a name="1-slurm-turns-resource-requests-into-running-work"></a>

## 1. Slurm 将资源请求转化为正在运行的工作

<a name="objective"></a>

### 目标

解释 Slurm 调度的对象，并区分从作业提交到执行过程中登录节点、控制器与工作节点的职责。

<a name="how-it-works"></a>

### 工作原理

Slurm 是由 SchedMD 开发和维护的开源工作负载管理器。它为应用提供集群资源访问能力，启动并监督其工作，在资源繁忙时将请求排队。**作业（job）**是在给定资源分配和时间限制下执行工作的请求。排队机制让众多用户共享集群，而无需手动挑选空闲机器。

三种角色各有不同职责：

| 角色 | 职责 |
| --- | --- |
| 登录节点（login node） | 提供 shell，供用户准备文件、提交请求、检查结果。不适合执行长时间训练任务。 |
| 控制器（controller） | 运行 `slurmctld` 服务，跟踪资源和作业并作出调度决策。它不执行训练工作负载。 |
| 工作节点（worker）或计算节点（compute node） | 运行 `slurmd`，接受分配的工作。其 `slurmstepd` 进程监督作业步骤及其输入/输出。这里的 CPU、GPU 实际执行应用。 |

**分区（partition）**是具有调度规则的一组命名工作节点，例如最大运行时间、允许的用户。分区可能重叠。**资源分配（allocation）**是授予某个作业的资源；分区本身并不代表已为你预留资源。

例如，两个工作节点各提供一个 GPU。申请一个节点上的一个 GPU，可以放在任意符合条件的工作节点。但是申请一个节点上的两个 GPU，不能因为整个集群共有两个 GPU 就认为能够满足。资源放置要求与总资源数量同样重要。

客户端命令联系 Slurm，控制器选择符合条件的资源，工作节点执行分配到的进程。控制器协调工作，但不是所有应用数据和日志字节都要途经的中转节点。

<a name="practice"></a>

### 实践练习

一个已提交作业正在等待，而用户仍可在登录节点键入命令。哪个组件决定作业何时开始？应用会在哪里运行？

答案：`slurmctld` 决定何时可以授予资源。应用运行在分配到的工作节点上，而不是登录 shell 或控制器进程中。

<a name="mental-model"></a>

### 思维模型

登录节点是工作台，控制器分配资源，工作节点执行应用。资源请求必须满足符合条件的放置方式，不能只看集群资源总量。

<a name="2-soperator-maintains-slurm-inside-kubernetes"></a>

## 2. Soperator 在 Kubernetes 中维护 Slurm

<a name="objective-1"></a>

### 目标

解释 Soperator 服务角色和工作节点 NodeSet 如何关联 Kubernetes 资源，不要将 Pod 放置与 Slurm 作业调度混淆。

<a name="how-it-works-1"></a>

### 工作原理

Soperator 是 Nebius 提供的开源 Slurm Kubernetes Operator。**Operator** 是一种控制器，持续对比声明式配置和运行中的资源，调节两者差异（reconcile）。Kubernetes 将容器放置在已预置的机器上，管理容器生命周期；Nebius 基础设施提供底层计算资源。

Kubernetes **node（节点）**是容器的宿主机。**Pod** 将共同运行在一个节点上的容器组织起来。在 Soperator 中，Slurm 工作节点由工作 Pod 表示，它与底层 Kubernetes 节点不是同一个对象。一般情况下，Slurm 作业在已有工作环境中运行，而不是每提交一个作业就创建一个新的 Kubernetes Pod。

下文组件名称遵循课程环境所用的 Soperator 4.1.8 版本。**自定义资源（custom resource）**通过产品专用对象扩展 Kubernetes。`SlurmCluster` 声明 Slurm 集群。其 `spec.slurmNodes` 配置在源代码中用 `SlurmNodes` 类型表示，描述各服务角色：

| SlurmNodes 角色 | 提供的功能 |
| --- | --- |
| `controller` | `slurmctld` 服务及其调度配置和状态。 |
| `login` | 为用户提供安全 shell（SSH）访问及 Slurm 客户端工具。 |
| `accounting` | 启用时，`slurmdbd` 将作业与资源历史记录存入数据库。数据库可以位于外部，也可以通过 MariaDB 集成管理。 |
| `rest` | 启用时，`slurmrestd` 通过 HTTP 为软件客户端暴露 Slurm 的 REST 应用编程接口。shell 命令不依赖此接口。 |
| `exporter` | 启用时，暴露 Slurm 指标用于监控。它独立于调度器和账户记录数据库。 |

独立的 **NodeSet** 自定义资源描述一组工作 Pod，包括数量、放置策略和容器资源。Soperator 使用 Kubernetes StatefulSet 管理这些工作节点；StatefulSet 维护具有稳定标识的 Pod。每个工作节点运行 `slurmd` 并向 Slurm 注册其配置容量。NodeSet 对工作节点基础设施进行分组，Slurm 分区则按照调度策略对工作节点分组。即便两者成员完全相同，目的也不同。

宿主机物理容量、工作容器的资源预算以及作业的 Slurm 资源分配是三个不同的量。Kubernetes 需要给系统服务和其他容器保留空间，因此工作容器预算通常预留部分 CPU 与主机内存。容器 CPU 限制可能使工作受到节流，内存限制可能导致内存不足终止（OOM）。排查资源不匹配时，管理员需要同时检查 Slurm 宣告的可用容量和工作容器的实际限制。

辅助组件使这个环境能够正常使用。共享存储提供 **jail**（由登录、控制器和工作 Pod 挂载的公共 Linux 文件系统）。用户在登录会话及工作节点上的作业中能看到该环境；控制器也访问共享用户信息和 Slurm 配置。jail 有助于保持程序和库一致，但 `/tmp` 等特殊路径及设备、进程挂载仍为节点本地资源。populate-jail 作业初始化该文件系统。持久化存储还保存与配置相关的状态。**MUNGE** 在可信组件之间认证 Slurm 消息，但不能替代 SSH 访问控制或用户的调度权限。

健康检查有助于发现不健康的工作节点。它们可能被设置为 drained（排空），让新作业避开这些节点。可选的 Slurm exporter 和 NVIDIA Data Center GPU Manager（DCGM）遥测提供不同视角：调度器状态与 GPU 测量值。Pod 恢复本身不会恢复训练进程丢失的状态；应用仍需要检查点及适当的重启策略。

因此存在两层调度决策：Kubernetes 将工作 Pod 放在宿主机上，随后 Slurm 在符合条件的工作节点内分配应用资源。Pod 运行中并不能证明其 Slurm 工作节点可以承接作业。

<a name="practice-1"></a>

### 实践练习

一个工作 Pod 正在运行，但 Slurm 将对应工作节点标为 drained。用户应期待新 GPU 作业在这里开始运行吗？

答案：不应如此期待。Kubernetes 可用性与 Slurm 调度资格是不同的状态。Slurm 会排除排空节点，不向其分配新作业；Operator 或管理员需要调查原因。

<a name="mental-model-1"></a>

### 思维模型

Soperator 在 Kubernetes 上维护 Slurm 环境。SlurmNodes 配置各项服务，NodeSet 定义工作节点，Slurm 在由此产生的符合条件的资源上调度作业。

<a name="3-describe-the-work-before-requesting-resources"></a>

## 3. 在申请资源之前描述工作

<a name="objective-2"></a>

### 目标

区分作业、步骤和任务，计算小型 GPU 作业的资源请求量，不把主机内存与 GPU 显存混淆。

<a name="how-it-works-2"></a>

### 工作原理

**作业步骤（job step）**是在作业资源分配内启动的一次执行，通常通过 `srun` 创建。**任务（task）**是 Slurm 为该步骤启动的一个进程。任务可以创建线程或子进程，但不会自动增大其资源分配。例如，一个作业可以先运行准备步骤，再运行训练步骤，复用已分配的资源。

选择命令行选项前先写出进程布局：

| 选项 | 含义 |
| --- | --- |
| `--nodes=2` | 申请两个节点。 |
| `--ntasks=2` | 总共申请两个 Slurm 任务。 |
| `--ntasks-per-node=1` | 每个选定节点申请一个任务。同时指定两种任务选项时，其总数必须一致。 |
| `--cpus-per-task=4` | 每个任务申请四个配置好的 Slurm CPU 资源。 |
| `--gpus-per-node=1` | 每个节点申请一个 GPU。 |
| `--mem=16G` | 每个节点申请 16 GiB 主机内存，而非 GPU 显存。 |
| `--time=00:10:00` | 设置十分钟的作业时间限制。 |
| `--partition=NAME` | 选择符合条件的分区。 |
| `--account=NAME` | 将作业记入已授权的 Slurm 账户。 |

两个节点、每节点一个任务、每任务四个 CPU、每节点一个 GPU，这一请求共预留两个任务、八个 CPU 和两个 GPU。设置 `--mem=16G` 时，每个节点都必须提供所申请的主机内存。这些是说明性质的资源请求示例，不是通用的 CPU/GPU 配比建议。根据站点配置，一个 Slurm CPU 可能表示一个核心或一个硬件线程。

当作业需要更多工作节点资源时，增大 `--cpus-per-task` 或 `--mem`。这些选项用于申请更大的 Slurm 资源分配，并不会增大工作容器的 Kubernetes 限制或底层机器容量。如果工作容器预算配置过小，管理员必须先纠正配置，更大的作业才能利用宿主机剩余容量。

GPU 申请选项具有不同的作用范围。`--gpus-per-task=1` 将 GPU 数量与任务关联，`--gpus-per-node=1` 则与节点关联。较早的通用资源选项 `--gres=gpu:1` 也按节点申请 GPU。采用站点所支持的形式，不要叠加等效选项。Slurm 的 `--gpus*` 选项需要适当的资源选择配置。GPU 可见性和绑定取决于所分配资源及站点的隔离设置，不要通过覆盖 `CUDA_VISIBLE_DEVICES` 访问未获分配的 GPU。

管理员授予登录身份和 Slurm 账户/分区访问权限。Linux 用户组控制文件系统权限，Slurm 账户控制调度与计费关联，两者不能互换。将代码、输入及所需软件环境放在工作节点可访问的位置。Slurm 会传输批处理脚本，但不会传输脚本所引用的全部文件。Soperator 的共享 jail 有助于访问，但登录节点本地的临时文件仍不适合存放工作节点必需的输入。

<a name="practice-2"></a>

### 实践练习

一个单节点作业申请两个任务、每任务三个 CPU 和一个 GPU。需要多少 CPU 和多少 GPU？提高 `--mem` 会增加 GPU 显存吗？

答案：在该节点上需要六个 Slurm CPU 和两个 GPU。提高 `--mem` 会申请更多主机内存，不能扩大 GPU 的物理显存。

<a name="mental-model-2"></a>

### 思维模型

先描述进程，然后预留这些进程所需的 CPU、GPU、主机内存和时间。资源总数和放置必须一致。申请容量不会自动使应用并行化。

<a name="4-choose-batch-or-interactive-execution"></a>

## 4. 选择批处理或交互式执行

<a name="objective-3"></a>

### 目标

在 `sbatch`、`salloc` 和 `srun` 之间进行选择，并解释命令在哪里执行及输出写到哪里。

<a name="how-it-works-3"></a>

### 工作原理

`sbatch` 提交脚本；Slurm 接受后返回作业 ID。接受并非完成，作业可能在队列中等待。之后 Slurm 在分配到的一个工作节点上运行一份批处理脚本。脚本内的 `srun` 创建步骤并启动任务。

考虑保存在共享项目目录、名为 `job.sbatch` 的小示例。它申请一个 GPU，打印设备信息，不是性能测试。示例使用已获授权的默认分区/账户。如果站点没有合适默认值，加入站点提供的 `--partition` 和 `--account` 参数。

```bash
#!/bin/bash
#SBATCH --job-name=device-check
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=2
#SBATCH --gpus-per-node=1
#SBATCH --mem=4G
#SBATCH --time=00:05:00
#SBATCH --output=%x-%j.out
#SBATCH --error=%x-%j.err
set -euo pipefail
srun bash -euc 'hostname; nvidia-smi --query-gpu=name,memory.total --format=csv'
```

在已存在且工作节点可以访问的私有工作目录中将此脚本保存为 `job.sbatch`。Slurm 在作业正文开始前向该目录写入日志。

```bash
sbatch job.sbatch
```

`%x` 会被作业名称替换，`%j` 会被作业 ID 替换。以虚构作业 ID `12345` 为例，标准输出为 `device-check-12345.out`，标准错误为 `device-check-12345.err`。批处理工作目录默认是提交目录；`--chdir` 可以选择其他工作节点可访问的目录。如果没有指定输出路径，Slurm 一般会在工作目录下写入 `slurm-JOBID.out`，这解释了从 home 目录提交后为何出现额外文件。`#SBATCH` 行是 Slurm 指令，`$HOME` 等 shell 变量不会在其中展开。请将指令放在可执行 shell 行之前。

在交互式会话中，**资源分配**和**执行**是两个独立步骤。`salloc` 等待资源，并启动使用该资源分配的命令或 shell。默认 shell 通常仍留在提交主机上；预留 GPU 并未把 shell 移到工作节点上。`srun` 用于启动工作节点侧的 shell：

```bash
salloc --nodes=1 --ntasks=1 --cpus-per-task=2 \
  --gpus-per-node=1 --mem=4G --time=00:10:00
srun --ntasks=1 --pty bash
hostname
nvidia-smi
exit  # Leave the worker shell.
exit  # Leave the salloc shell and release the allocation.
```

按照顺序交互执行，等待资源分配后再启动步骤。`--pty` 为工作节点侧 shell 提供伪终端。独立的 `srun` 也可以一次申请资源并执行命令，可能需要等待资源。在已有资源分配中，通常会启动一个使用该资源分配的步骤。交互式输出返回终端；批处理输出写入配置好的文件。断开 SSH 不等于显式结束交互式资源分配。

<a name="practice-3"></a>

### 实践练习

用户成功运行 `salloc` 后，在由此产生的登录主机提示符处键入 `python train.py`。为什么存在问题？什么操作能改变执行位置？

答案：普通命令在登录主机上的该 shell 中执行。假设工作节点上程序及环境均可用，`srun python
train.py` 会将应用作为工作节点侧步骤启动。仅分配资源不能迁移执行位置。

<a name="mental-model-3"></a>

### 思维模型

`sbatch` 调度脚本，`salloc` 为交互式会话预留资源，`srun` 启动任务。提交前应准备好日志目录；区分已受理请求与已完成工作。

<a name="5-count-slurm-tasks-and-pytorch-workers-separately"></a>

## 5. 分别计算 Slurm 任务与 PyTorch 工作进程

<a name="objective-4"></a>

### 目标

阅读一个双节点 PyTorch 启动示例，计算它创建的 Slurm 启动器任务数量和 GPU 训练进程数量。

<a name="how-it-works-4"></a>

### 工作原理

分布式应用协调多个进程。**rank（进程秩）**标识应用进程组中的一个进程，**world size（全局进程数）**是该组的进程数量。Slurm 和应用启动器可以创建不同层级的进程，因此两者计数不必相同。

PyTorch 的 `torchrun` 启动训练工作进程，并提供分布式环境。一种常见布局是每个节点一个 Slurm 任务，每个任务运行一个 `torchrun` 启动器，并为每个本地 GPU 启动一个子工作进程。

对于每个节点分配到八个 GPU 的两个节点，此布局具有两个 Slurm 任务和十六个训练进程：两个启动器，每个启动八个子进程。它需要 GPU 课程中描述的单独双节点八 GPU 环境，而不是双节点各一个 GPU 的基础集群。此示例解释启动机制，不用于测量网络性能，也不是完整训练程序。

阅读下面的批处理脚本正文，其指令应申请 `--nodes=2`、`--ntasks=2`、`--ntasks-per-node=1` 和 `--gpus-per-node=8`，以及与每个启动器相适应的 CPU、主机内存和时间。应用 `train.py` 必须已经实现分布式训练并正确选择本地 GPU；本纯文本课程不提供该应用。

```bash
mapfile -t hosts < <(scontrol show hostnames "$SLURM_JOB_NODELIST")
export MASTER_ADDR="${hosts[0]}"
export MASTER_PORT=29500  # Choose an available, site-permitted port.
srun --ntasks=2 --ntasks-per-node=1 bash -euc '
  torchrun --nnodes=2 --nproc-per-node=8 \
    --node-rank="$SLURM_PROCID" \
    --master-addr="$MASTER_ADDR" --master-port="$MASTER_PORT" \
    train.py
'
```

两个启动器联系同一个已分配的首个主机及端口，建立进程组。工作节点之间必须能够访问该地址，端口不能与另一个作业冲突；它不是要公开到互联网的监听端口。单引号使每个启动的 shell 展开自己的 `SLURM_PROCID`，从而使启动器的 rank 分别为 0 和 1。`scontrol show hostnames` 将 Slurm 压缩的节点列表展开成独立的主机名。

| 变量 | 本布局中的含义 |
| --- | --- |
| `SLURM_JOB_ID` | 此资源分配的作业 ID。 |
| `SLURM_JOB_NODELIST` | 已分配的 Slurm 节点名称。 |
| `SLURM_NTASKS` | 两个 Slurm 启动器任务，不是十六个训练 rank。 |
| `SLURM_PROCID` | 各 Slurm 任务的全局索引，此处用作启动器节点 rank。 |
| `RANK`, `LOCAL_RANK`, `WORLD_SIZE` | `torchrun` 为每个子进程设置的全局索引、本地 GPU/进程索引及十六进程的组大小。 |

如果应用支持相应初始化方式，也可直接使用每 GPU 对应一个 Slurm 任务的布局。不要将十六个 Slurm 任务和每个任务八个 `torchrun` 子进程结合使用；这样会启动 128 个训练进程，使拟使用的十六个 GPU 被过量分配。`torchrun` 不会自动将每个 Slurm 变量都转换成正确的分布式配置。

<a name="practice-4"></a>

### 实践练习

一个新集群有四个节点，每个节点四个 GPU。每节点使用一个启动器，每 GPU 启动一个子进程。Slurm 任务数与训练 world size 分别是多少？

答案：四个 Slurm 任务、十六个训练进程。申请四个节点的资源分配，在每个节点启动一个任务，每个启动器启动四个子进程。总进程数仍为十六，但放置布局与跨节点通信发生了变化。

<a name="mental-model-4"></a>

### 思维模型

分别计算启动器进程和训练进程。Slurm 提供资源分配及启动器放置，`torchrun` 为应用提供子工作进程 rank。

<a name="6-follow-a-job-from-queue-to-completion"></a>

## 6. 从排队到完成追踪作业

<a name="objective-5"></a>

### 目标

为等待、运行和已完成的作业选择合适命令，再结合调度器记录与应用输出判断发生了什么。

<a name="how-it-works-5"></a>

### 工作原理

先明确你需要回答的问题。`sinfo` 描述分区及节点，`squeue` 描述当前作业。使用自己的用户筛选条件及精简输出格式，不要反复请求整个集群的状态。

```bash
sinfo -o '%P %a %l %D %t %G'
squeue --me -o '%.18i %.12j %.10T %.10M %.6D %R'
```

`sinfo` 的输出列表示分区、可用性、时间限制、节点数量、节点状态及 GPU 等通用资源。分区旁的星号表示默认分区。`squeue` 示例中的列为作业 ID、名称、状态、已运行时间、节点数量、原因或已分配节点。这些是调度器记录的数据，不是 GPU 利用率测量结果。

处于 pending 状态的作业尚未开始。`Resources` 表示当前缺少申请的资源；`Priority` 表示优先级更高的作业排在前面；`Dependency` 表示需要先满足另一个条件。更改资源数量之前，应检查资源请求与等待原因。排空或停机的工作节点需要管理员调查，不应由学习者强行恢复服务。

将 `job_id` 设置为提交时实际返回的 ID；下面的 `12345` 是虚构示例。`scontrol show job` 展示资源请求、工作目录、输出路径、状态及原因等详细信息：

```bash
job_id=12345
scontrol show job "$job_id"
squeue --steps --jobs="$job_id"
```

对于运行中的步骤，如果站点的账户记录插件采集这些数据，`sstat` 可以报告采样得到的进程内存和 CPU 统计量。`--allsteps` 包含作业的运行中步骤，而不是自动选中某一个步骤：

```bash
sstat --jobs="$job_id" --allsteps \
  --format=JobID,AveCPU,MaxRSS
```

**RSS（Resident Set Size，驻留集大小）**是进程内存度量。`MaxRSS` 不是 GPU 显存总量，也不是跨 rank 的加总值。缺失值可能表示采集不可用、步骤已经结束，或采样错过了短时工作，不能证明资源占用为零。按照 `scontrol` 报告的输出路径查找日志。此前的批处理示例中，当文件已存在时：

```bash
tail -n 40 "device-check-${job_id}.out"
tail -n 40 "device-check-${job_id}.err"
```

当作业退出 `squeue` 后，如果已启用持久化账户记录功能，使用 `sacct`。它会报告资源分配及其各步骤，包括批处理脚本和带编号的 `srun` 步骤：

```bash
sacct --jobs="$job_id" \
  --format=JobID,JobName,State,ExitCode,Elapsed,AllocCPUS,MaxRSS
```

`COMPLETED` 表示 Slurm 观察到成功完成；`FAILED`、`TIMEOUT`、`OUT_OF_MEMORY` 和 `CANCELLED` 需要不同解释。`ExitCode` 包含以冒号分隔的退出状态和信号；`0:0` 表示两者都未指示失败。同时查看步骤记录与批处理作业行：忽略失败命令的脚本仍可能成功退出。即使退出正常，也不能证明模型正确、输出有效或性能提高。应检查应用自身的完成状态及正确性证据。如果账户记录功能已关闭，保留日志和应用产物；历史记录为空不代表成功。

要停止自己的某个作业，先使用 `scontrol` 核实作业 ID 与身份，再取消该确切作业：

```bash
scancel "$job_id"
```

取消会终止工作，不属于只读诊断。当只想取消一个作业时，避免取消用户的全部作业。同理，在繁忙的资源分配中启动另一个 `srun` 步骤会消耗资源，且可能等待；这不是被动监控。应优先查询队列、账户记录和日志。避免使控制器承受不必要负载的密集轮询。

<a name="practice-5"></a>

### 实践练习

一个作业从 `squeue` 中消失。批处理作业行显示 `COMPLETED`，但一个 `srun` 步骤显示 `FAILED`，也没有找到预期结果。工作负载成功了吗？接下来应检查哪两项内容？

答案：尚无成功证据。检查该步骤的退出码和应用标准错误日志；重新提交前修正脚本的失败传递机制。控制器完成记录不能替代应用正确性的证据。

<a name="mental-model-5"></a>

### 思维模型

使用 `sinfo` 查询容量，`squeue` 与 `scontrol` 查询当前状态，`sstat` 查询可获得的运行步骤统计量，`sacct` 加日志查询历史。始终将证据关联到准确的作业，并独立验证应用成功情况。

