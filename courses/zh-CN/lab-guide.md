> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/README.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="performance-engineering-courses"></a>

# 性能工程课程

**[探索课程](https://nebius.github.io/nebius-ps-services/courses/index.html)**

网站介绍八门课程、一个高级实验集合以及一份共享实验指南，提供建议阅读顺序及所有资源的直达链接。Soperator 使用说明性文字和带答案的问题；GPU 性能工具是没有练习的参考课程；GPU 性能工程中的 PyTorch 使用图示示例，不包含实验或练习；高级实验通过实践指南开展教学。

从 [Soperator](soperator--COURSE.md) 开始，使用[实验指南](lab-guide.md)为实践做好准备，然后先学习[GPU 性能工具](gpu-performance-tools--COURSE.md)及[GPU 性能工程中的 PyTorch](pytorch-gpu-performance-engineering--COURSE.md)，再学习 [GPU 基础](gpu-fundamentals--COURSE.md)和 [GPU 性能优化](gpu-optimizations--COURSE.md)。工具课程介绍实践实验所使用的命令和证据。三小时的 PyTorch 阅读课程通过简短带注释的示例，建立阅读张量操作和推理优化方法的能力；这两门阅读课程都不需要集群。之后可继续 [LLM 训练](llm-training--COURSE.md)、[LLM 推理](llm-inference--COURSE.md)或[自定义 CUDA 内核](custom-cuda-kernels--COURSE.md)，这三个专门方向彼此独立。[高级实验](advanced-gpu-communication--COURSE.md)负责多 GPU、多节点实验。

[浏览课程目录](README.md)

每门实践课程提供完整实验源码、命令及一个包含 Grafana 仪表板和 Small、Large 规模结果的 ZIP 压缩包。使用 ZIP 进行对比；使用 `sync-labs.sh` 将可执行源码复制到集群。本指南负责共享设置、作业提交和访问方式，每个实验解释自身实验方法及结果。

<a name="how-to-set-up-the-lab"></a>

## 如何设置实验环境

[在线阅读本指南](https://nebius.github.io/nebius-ps-services/courses/lab-guide.html)。

网页版本由本 README 生成，包含相同说明。**工作站（Workstation）**指你的电脑；**登录节点（Login node）**指通过 SSH 登录后的环境。Slurm 分配 GPU 工作节点执行工作负载。下方命令使用 Bash，默认同步目标为登录节点上的 `$HOME/courses`；如果选择了其他同步目标，请调整此路径。

新环境按顺序进行设置。若已安装集群及工具，请[同步源码](#synchronize-the-sources)、[准备可用实验](#lab-preparation)，然后[运行实验](#how-to-run-the-labs)。正常同步会在准备工作之前配置 Grafana 发布。

<a name="prepare-your-workstation"></a>

### 准备工作站

安装 [uv](https://docs.astral.sh/uv/getting-started/installation/)、Git、kubectl、SSH 和 rsync。为你的项目安装并配置 [Nebius CLI](https://docs.nebius.com/cli/install)。登录账户需要通过 SSH 密钥访问，并拥有与工作节点共享且路径相同的存储空间。

克隆源码并在独立的 Python 3.12 工具环境中安装 cxcli。可编辑安装使用当前检出的源码。`update-shell` 将 uv 的命令目录添加到以后打开的 shell；PATH 那一行使其在当前 shell 中生效。

```bash
git clone https://github.com/nebius/nebius-ps-services.git
cd nebius-ps-services
uv tool install --python 3.12 --editable ./services/nebius-cxcli
uv tool update-shell
export PATH="$(uv tool dir --bin):$PATH"
nebius-cxcli --version
cd courses
export COURSES_ROOT="$PWD"
```

<a name="create-or-select-soperator"></a>

### 创建或选择 Soperator

Soperator 在 Kubernetes 上运行 Slurm。五门常规 GPU 课程每次资源分配使用一个完整的 H100，需禁用多实例 GPU（MIG）分区。准备两个各有一个 H100 的工作节点，或复用高级集群并进行单 GPU 资源分配。高级通信需要两个各有八个 H100 SXM 的工作节点、节点内 NVLink/NVSwitch 以及处于活动状态的 InfiniBand。仅有 TCP/IP 不能满足这一实验路线的条件。预置集群之前检查配额和硬件可用性。

运行向导，使用它输出的配置路径和确切目标名称。保留本地监控和用于性能分析器报告的持久化 `/data` 存储。`render` 生成部署产物，`deploy` 应用配置。如果已有准备好的集群，应复用其已验收配置。

```bash
nebius-cxcli soperator create ./deployments
export CLUSTER_CONFIG='<absolute path to config.yaml>'
export CLUSTER_TARGET='<exact configured Soperator target>'
nebius-cxcli render "$CLUSTER_CONFIG"
nebius-cxcli deploy "$CLUSTER_CONFIG"
```

将 Kubernetes 凭据保存到私有 kubeconfig。使用本次部署的集群 ID，并显式选择其 context。正常同步将保存此 kubeconfig 和 context，用于监控及登录节点发现；之后更改当前 context 不会改变其指向。参考 [Nebius 集群连接](https://docs.nebius.com/kubernetes/connect)。

```bash
export KUBECONFIG='<absolute path to this cluster kubeconfig>'
nebius mk8s cluster get-credentials --id '<cluster ID>' --external --kubeconfig "$KUBECONFIG"
export CLUSTER_CONTEXT='<context for this cluster>'
kubectl config use-context "$CLUSTER_CONTEXT"
kubectl config current-context
```

<a name="install-profiling-and-grafana"></a>

### 安装性能剖析工具与 Grafana

**工作站：**在更改监控或导入仪表板之前，安装一对 Nsight 工具以及专用查看器。安装性能剖析工具要求已有与配置及渲染状态相匹配的已验收部署。

```bash
nebius-cxcli soperator profiling install "$CLUSTER_CONFIG" --target "$CLUSTER_TARGET" --interactive
```

首次使用凭据时采用掩码提示。有效凭据会自动复用；如果重新运行时必须使用已有凭据，请用 `--no-interactive`。安装程序会打印连接说明；之后访问时请使用 [show 命令](#browsing-grafana-and-nsight-profilers)。

安装 Grafana 之前，审查项目中待生效的变更：此命令会保存监控设置、重新生成产物，并执行**整个项目的部署**。它安装 Grafana 和 Pushgateway，并配置原生 VMAgent 对实验结果的抓取。保持指标存储模式为 **local（本地）**；**both（两者）**也支持课程回读，但仅远程存储不足以满足要求。如果已有已验收的安装，请复用。

```bash
nebius-cxcli grafana install --config "$CLUSTER_CONFIG" --target "$CLUSTER_TARGET" --pushgateway
```

<a name="import-course-dashboards"></a>

### 导入课程仪表板

按照 [Grafana 浏览说明](#browsing-grafana-and-nsight-profilers)进行连接。在 Grafana 中使用 **Dashboards → New → New folder** 创建 `course-gpu-fundamentals`，或选择其已有文件夹。复制地址栏 `/dashboards/f/<uid>/...` 中的 UID；文件夹名称并不是 UID。

```bash
export COURSE='gpu-fundamentals'
export COURSE_GRAFANA_FOLDER_UID='<observed folder UID>'
cd "$COURSES_ROOT/$COURSE"
nebius-cxcli grafana import ./reference/grafana --recursive \
  --config "$CLUSTER_CONFIG" --target "$CLUSTER_TARGET" \
  --folder-uid "$COURSE_GRAFANA_FOLDER_UID"
```

在向导中为 `course-soperator-metrics` 选择已安装的本地指标数据源。导入操作将仪表板声明保存到部署项目并立即安装这些仪表板。同步修改过的仪表板后，使用 `--overwrite` 重复导入以显式更新。打开导入的仪表板检查内容。其他课程使用独立的 `course-<course-name>` 文件夹重复上述操作。发布测量值是后续步骤；空面板不会阻止第一次 GPU 检查。

<a name="synchronize-the-sources"></a>

### 同步源码

**工作站：**平台设置和仪表板导入完成后，运行两个 [cxcli show 命令](#browsing-grafana-and-nsight-profilers)，按照打印的说明访问服务。保持笔记本电脑上的端口转发终端运行；`show` 本身不会启动转发。

```bash
cd "$COURSES_ROOT"
./sync-labs.sh
```

正常同步会在独立 uv 环境中准备工作站固定版本依赖、检查已安装的监控服务、保存私有连接设置，并将这些设置随课程源码传输。它确保登录节点上的 Python 3.12 和 venv 支持，然后打开 SSH。源码和设置验证必须成功才能打开 shell。若设置或报告交付工具集不完整，同步会在联系目标机器之前拒绝执行。只存在于远端的结果和运行时历史会得到保留。

首次使用时从设置终端读取 `CLUSTER_CONFIG`、`CLUSTER_TARGET`、`KUBECONFIG` 和 `CLUSTER_CONTEXT`，并提示输入缺失值。私有配置会记录已验证的输入、SSH 选项和生成的工作区标识，因此后续同步可在新终端中执行，而不必重新导出变量。使用 `--configure` 重新检查设置输入。监控和登录节点发现使用同一个显式 kubeconfig/context。

使用 `./sync-labs.sh 'user@<login address>'` 选择其他账户或显式指定端点。`--identity`、`--port` 和 `--dest` 同时作用于源码和设置；参考 `./sync-labs.sh --help`。`--dry-run` 进行预览，`--sync-only` 仅传输源码；两者都不会安装依赖、修改监控设置或打开 shell。`--local-only` 允许向尚未配置发布的目标位置执行正常同步，也不会配置发布。它拒绝已配置发布的目标；如需仅对单个作业关闭发布，请使用 `COURSE_AUTO_PUBLISH=0`。

**登录节点：**按照[实验准备](#lab-preparation)用一个命令准备所有可用实验，并在提交实验前阅读完成摘要。即使无关组件失败，只要已配置发布所需的依赖就绪，准备过程仍会初始化发布。不需要单独的监控命令、导出变量、`source` 或 `scp`。重复准备会保留已安装软件、发布标识、序列号、日志记录及结果。

设置成功证明软件准备和发布配置完毕；硬件与实时监控验证是独立事项。未配置的设置使结果保留在本地。若之后通过正常同步传入相关设置，使用相同的准备选项再次运行。设置必须包含正常同步写入的带版本监控标识；缺少标记的设置会被拒绝，并且不被重写。无效设置或变化的集群/后端绑定会失败，不会重置历史。如果交付确认中断，同步会检查目标位置的摘要；若结果仍不明确，将阻止登录，直到再次同步并确认交付成功。

<a name="lab-preparation"></a>

## 实验准备

**实验运行时（lab runtime）**包含实验所需的 Python 环境、库、工具和模型文件。提交工作之前在**登录节点**准备软件；作业恢复已保存的运行时，绝不安装依赖。

<a name="before-running-preparation"></a>

### 运行准备工作之前

在受支持的 **Ubuntu 24.04 x86_64 登录节点**上使用已同步的源码，需要 Python 3.12，以及与工作节点共享且路径相同的存储。正常 `sync-labs.sh` 准备 Python 并打开 SSH，`--sync-only` 不做这两件事。下载和构建需要网络连接及足够共享存储，以容纳软件包、模型权重、编译后的库和未压缩的容器镜像。镜像临时文件也使用共享课程文件系统。缺少的操作系统软件包需要 root 或无需密码的 sudo 权限；否则请集群所有者安装。

默认准备包括 Apptainer 和可选容器练习的缓存镜像。具有特权的 root Soperator jail 需要已有的挂载命名空间和 chroot 能力；受限 jail 需要由管理员提供受支持的会话。准备过程不授予额外权限，也不会替换集群驱动、系统 CUDA、Slurm、Nsight 或 Grafana。工作节点设备隔离、嵌套容器支持及性能分析器访问仍需要相应实验检查。

<a name="prepare-all-available-labs"></a>

### 准备所有可用实验

同步源码并打开 SSH 后运行：

```bash
python3.12 "$HOME/courses/tools/lab-setup.py"
```

命令从自身位置发现完整课程目录，即使你的终端位于某个课程目录中也可正常工作。如果使用单独复制的实践课程，从该课程目录运行 `python3.12 tools/lab-setup.py`，准备它的可用实验与依赖。阅读课程没有可执行实验，会被跳过。

ASCII 旋转指示符显示当前阶段/组件、已完成组件数量、经过时间及日志位置。重定向输出时使用定期文本进度。下载、编译和镜像准备可能需要较长时间；设置过程不提供预估耗时。详细输出保存在私有 `.runtime/setup-logs/` 文件中。

准备过程在 Slurm 需要它们之前先创建私有结果、日志及作业目录。重新运行时保留已有文件，将安全且由当前用户拥有的结果目录权限收紧为 `0700`，并拒绝符号链接、其他用户所有或可被多方写入的目录。

<a name="what-gets-prepared"></a>

### 准备哪些内容

默认选项包含可用课程中每种声明的实验变体、性能剖析路径和辅助启动器。共享依赖及固定模型快照会复用；不兼容的软件包保存在独立环境中。设置过程还会在这些环境内构建原生扩展，用户不需要手工激活环境或配置编译器。

| 软件 | 用途 |
| --- | --- |
| 常规 Python/PyTorch 环境及发布工具 | 基础、优化、训练、推理和常规高级实验 |
| 受管理的原生 CUDA 工具包、构建工具和固定 CUTLASS 源码 | 编译 CUDA C++ 练习而不运行 GPU 检查或替换系统 CUDA |
| Fabric 工具、NCCL tests、NIXL、Megatron Bridge 和 Dynamo | 适用的高级通信、分布式训练及推理服务实验 |
| 独立固定环境中的原生 vLLM 与 AIPerf | 推理引擎、客户端及基准测试 |
| 隔离的 Transformer Engine/PyTorch 与原生构建依赖 | 训练实验 22，比较 FP8 与更高精度 |
| Apptainer 和不可变的 CUDA、TensorRT-LLM 与 Dynamo 镜像 | 可选的容器学习活动 |

小模型练习共享固定的 Qwen2.5-0.5B 快照；投机推理服务还使用 1.5B 模型，相关 Dynamo 实验共享 Qwen3-8B。标签分别表示大约五亿、十五亿和八十亿参数。模型产物审计在执行时获取元数据，不下载权重。

容器练习仍属于学习者的可选活动，但其软件包含在默认准备范围内。设置过程在没有 GPU 的登录节点构建镜像，作业使用已记录的不可变镜像标识。正常执行、服务启动、预热、数值一致性和性能分析器采集仍属于实验内容。

<a name="prepare-without-containers"></a>

### 不使用容器进行准备

要推迟容器镜像下载和构建，请运行：

```bash
python3.12 "$HOME/courses/tools/lab-setup.py" --exclude containers
```

此命令准备原生软件，跳过依赖镜像的运行时，也跳过仅用于镜像的依赖。附加 `--plan` 预览选择结果。摘要将这些运行时标记为 **excluded（排除）**；容器练习在使用前仍需要准备。共享原生依赖仍包含在内，已存在的镜像和运行时记录保留。之后执行默认命令准备省略的软件；已有效完成的组件和镜像将被复用，不重新下载或构建。

<a name="read-the-completion-summary"></a>

### 阅读完成摘要

课程摘要报告 **installed（已安装）**、**reused（已复用）**、**hardware-skipped（因硬件条件跳过）**、**excluded（排除）**、**failed（失败）** 和 **dependency-blocked（依赖阻塞）**的运行时。汇总报告是 `.runtime/setup.json`；是否能激活以组件和运行时回执为准。复用的运行时已通过对当前输入的完整性检查。

准备过程检查配置的 Slurm 容量，不分配工作节点。不受支持的子集被显式标记为因硬件条件跳过，而未知硬件仍处于未验证状态。高级多节点实验仍需前文所述两个各八个 H100 的工作节点；较小的集群可能跳过相关运行时。

先准备原生组件，再在隔离的工作进程中准备镜像及依赖镜像的组件。普通失败阻塞其依赖项，其他独立组件继续工作。容器命名空间失败不会破坏已完成的原生工作。不安全的软件包计划、损坏的软件包管理器状态、无效共享状态或源码验证失败会使准备工作停止。

安装或配置失败返回非零退出状态。已成功准备的实验仍可使用：在选择实验前查看报告及指定日志。已配置的自动发布在所需依赖准备好后初始化，即使有无关组件失败也一样。发布标识和历史保持不变。没有私有监控设置时，结果保留在本地；笔记本电脑进行正常同步时会传入这些设置。

**准备完成仅表示软件已准备，不表示 GPU、模型、Fabric 或性能分析器检查已通过。** 继续进行[基本执行](#check-basic-gpu-execution)，再按照所选实验的原生提交及验证步骤操作。

<a name="safe-reruns-and-targeted-repair"></a>

### 安全的重新运行与定向修复

同一时间只运行一个设置命令。所有组件共享一个 `.runtime` 安装存储、缓存和设置锁。同步、修改源码或安装中断后，重新运行相同命令。有效且已完成的版本、模型及镜像将复用；对于未变化且此前成功的情况，重新运行时只做完整性检查，不安装软件包、不下载、不编译、不重建镜像。保留已有结果、日志、发布序列及日志记录。

以下命令预览所有准备工作，不执行写入或平台检查：

```bash
python3.12 "$HOME/courses/tools/lab-setup.py" --plan
```

计划采用 JSON 格式，不证明已准备就绪。对于定向修复，使用 `--lab` 或 `--launcher`，并指定带课程前缀的标识以避免名称歧义。实验 ID 省略源码扩展名；启动器名称包含 `.sbatch`：

```bash
python3.12 "$HOME/courses/tools/lab-setup.py" --lab custom-cuda-kernels/01_vector_add --plan
python3.12 "$HOME/courses/tools/lab-setup.py" --lab custom-cuda-kernels/01_vector_add
python3.12 "$HOME/courses/tools/lab-setup.py" --lab gpu-fundamentals/01_cpu_gpu_crossover --profiler all
python3.12 "$HOME/courses/tools/lab-setup.py" --launcher llm-inference/30_engine_profile.sbatch --experiment trtllm
```

定向命令默认对默认实验进行正常执行准备。将 `--experiment`、`--profiler`、`--device` 以及针对 sanitizer 实验的 `--sanitizer` 与选定实验匹配；这些选项要求 `--lab` 或 `--launcher`。`--profiler all` 准备诊断运行时，不进行采集。作业报告缺少或过期软件时会打印确切修复命令；在登录节点执行后提交新作业。修改内核后重新运行定向设置以编译内核；正确性、设备兼容性和 sanitizer 检查仍在实验中运行。

`--exclude containers` 也适用于定向准备。如果选定目标仅依赖容器运行时，设置会在作出变更前报告冲突；省略排除选项即可准备该目标。

失败时检查 `.runtime/setup-logs/`。软件包依赖或仓库冲突需要集群所有者修复；设置过程不会悄悄降级库。取消会停止新的工作，并等待当前系统软件包事务完成后释放锁。最终处理会检查已提交的回执，因此停止重新运行时，之前已准备且无变化的软件仍可使用。清理结束后再次执行。

分享错误摘录前删除凭据和私有地址。

<a name="how-to-run-the-labs"></a>

## 如何运行实验

<a name="check-basic-gpu-execution"></a>

### 检查基本 GPU 执行

**登录节点：**检查分区，并显式申请一个 GPU。星号标记默认分区；如果站点要求，则在 `srun` 或 `sbatch` 中添加 `--partition=<name>`。

```bash
sinfo --format='%P %a %D %G'
srun --nodes=1 --ntasks=1 --gres=gpu:1 nvidia-smi
```

软件准备完成后，通过兼容性实验的正常启动器提交作业：

```bash
cd "$HOME/courses/gpu-fundamentals"
sbatch slurm/10_compatibility_stack.sbatch --workload small
```

使用返回的作业 ID 及[下方检查步骤](#select-a-course-and-submit-a-job)，实验 ID 为 `10_compatibility_stack`。该实验记录 PyTorch、驱动、CUDA 构建/编译器版本和支持的 GPU 架构，然后检查一个极小的 GPU 张量操作。正确性通过证明该运行时能进行基本 GPU 执行，但不证明性能分析器、容器或 Fabric 已通过验证。

`nvidia-smi` 报告驱动支持的 CUDA 级别；`nvcc --version` 在已安装时报告编译器工具包，PyTorch 也有自己的 CUDA 构建版本。它们需要兼容，而非版本数字完全一致。预构建的 PyTorch wheel 不需要编译器。不要用通用工具包安装替换 Soperator 的 CUDA/驱动栈；请参阅 [NVIDIA 兼容性](https://docs.nvidia.com/deploy/cuda-compatibility/minor-version-compatibility.html)和 [Soperator 限制](https://github.com/nebius/soperator/blob/main/docs/limitations.md)。

<a name="select-a-course-and-submit-a-job"></a>

### 选择课程并提交作业

**登录节点：**从课程目录执行。遵循课程学习路线；实验编号标识文件，而非前置学习顺序。

```bash
export COURSE='gpu-fundamentals'
cd "$HOME/courses/$COURSE"
```

每个实验展示完整源码及正常/性能剖析提交命令。启动器恢复准备好的运行时；其 `#SBATCH` 指令选择日志并保留最大受支持资源分配。各 `srun` 步骤使用其声明的资源，因此有些已分配 GPU 可能空闲。准备工作在提交之前创建日志目录。

```bash
# Normal experiment: use its unprofiled measurements
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small
# Separate diagnostic run: supported Systems then Compute captures
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small --profiler all
```

`--workload small|large` 选择实验工作负载预设。`--profiler all` 运行受支持的诊断阶段，**不是正常基准测试**；不适用的分析器会记录为跳过。使用 `--profiler nsys` 或 `--profiler ncu` 进行单项受支持采集。调查正常运行之前先检查它的结果，再重复未开启剖析的运行以评估修改。

每次提交返回独立作业 ID。提交不表示完成：通过 `squeue` 查看队列进度，通过 `sacct` 查看作业/步骤状态和退出码。所选作业结束后检查其摘要：

```bash
JOB_ID='<job ID returned by sbatch>'
sacct -j "$JOB_ID" --format=JobID,State,ExitCode
cat "results/01_cpu_gpu_crossover/jobs/$JOB_ID/result.json"
```

对于其他作业使用对应实验 ID。`result.json` 记录申请范围与实际范围、阶段结果、正确性、测量值、报告路径和独立发布状态。要求调度器成功完成**并且**实验检查通过。缺失或不完整结果不算通过。

失败时检查 `results/LAB/logs/JOB_ID.out` 和 `.err`，然后检查 `results/LAB/jobs/JOB_ID/stages/STAGE/` 下受影响的阶段。保留这些文件，修复后提交新作业。原始测量 JSON 及原生报告保留在阶段目录内；合并摘要及性能分析器计时不能作为基准测试发布的输入。

只有在实验文档明确支持时才使用可选选择项：

| 选择项 | 用途 |
| --- | --- |
| `--experiment trials` | 三个综合实验中的独立试验 |
| `--experiment two-node` | 分布式扩展性变体 |
| `--experiment aiperf` | 流式客户端基准测试 |
| `--experiment trtllm` | 引擎性能剖析的容器变体 |
| `--experiment sanitizer --sanitizer memcheck` | CUDA 检查；可替换为 `racecheck`、`initcheck`、`synccheck`；不能与 Nsight 合用 |
| `--device cpu` 或 `--device cuda` | 在支持的学习/推理基础实验中选择设备 |

当程序选项和启动器选项重叠时，将程序选项放在 `--` 后，使显式设备/拓扑选择与采集一致。Fabric 实验还可能要求已通过验证的 `SERVER_HCA`/`CLIENT_HCA` 接口，或者 `TRAINING_REFERENCE`/`CONTEXT_REFERENCE` 检查点。按照所属实验要求：检查点必须来自匹配的 `--reference-only` 运行及其打印的 `final-weights.pt`，不能使用任意模型权重。

<a name="keep-existing-results"></a>

### 保留已有结果

新作业使用 `results/LAB/jobs/JOB_ID/` 和 `results/LAB/logs/`，先前结果、报告及已发布的组合不变。可选择从课程目录运行历史整理，创建通过验证的副本而不移动原始文件：

```bash
python3.12 tools/lab-setup.py organize-history --course-root "$PWD"
```

副本放在 `results/history/` 下。命令报告无法归属的文件，并拒绝冲突。历史记录从不作为新运行的证据。

<a name="publish-lab-results"></a>

### 发布实验结果

若在准备前已通过[同步配置监控](#synchronize-the-sources)，正常的 `sbatch` 作业会自动发布符合条件的结果。`publish_results.py` 验证原始记录，将声明的指标发送到 Pushgateway；VMAgent 将其抓取到本地 VictoriaMetrics，供 Grafana 使用。未开启剖析的基准测试计时器测量实验，采样得到的 GPU/节点遥测数据提供上下文。

![课程测量与 GPU 遥测流向 Grafana](../docs/grafana.png)

箭头表示数据流。VMAgent 发起抓取，Grafana 发起查询。

作业的 `result.json` 将发布与执行分别记录。缺少监控或发布失败不会使基准测试失效。如果写入已被确认接收但回读尚未确认，结果可能在之后才显示。在提交的环境中设置 `COURSE_AUTO_PUBLISH=0` 可关闭自动发布。同一已准备根目录下的所有课程共享安装标识与排序状态。

为独立验证监控系统，维护者使用已有的 `verify_monitoring.py` 检查实时服务、结果抓取和工作节点遥测。同步配置发布；成功的作业与精确的指标回读证明结果是否可见。

**登录节点，重试已登记作业的发布：**选择相应课程，恢复运行时并使用确切原始作业 ID。

```bash
cd "$HOME/courses/gpu-fundamentals"
source tools/course_env.sh 01_cpu_gpu_crossover --lab
"$COURSE_PUBLISH_PYTHON" tools/publish_results.py --lab 01_cpu_gpu_crossover --job JOB_ID
```

重试保留运行顺序，不能替换较新的成功结果。保留原始文件及私有发布日志。初始化之前的作业无法通过重放被变成最新运行。

要显式选择基线/候选方案，使用同一实验中两个符合条件、未经性能剖析的原始 JSON 文件。初始代数（generation）为 `0`；此后使用已审查的当前选择代数：

```bash
"$COURSE_PUBLISH_PYTHON" tools/publish_results.py --lab 01_cpu_gpu_crossover \
  --baseline '<original baseline JSON>' --candidate '<original candidate JSON>' \
  --expected-generation '<reviewed generation>'
```

无效对比、正确性失败及未经验证的运行时会被拒绝。正确性证据必须包括通过的检查且无检查失败；只有数值诊断信息不能证明成功。
如果交付结果不确定，配置会暂停发布，但作业继续保存结果。不要删除状态或反复重试。操作人员必须停止仍在进行的发布程序，并在使用报告的 key/generation 前通过监控系统所有者确认排队请求已处理完毕或清除：

```bash
"$COURSE_PUBLISH_PYTHON" tools/publish_results.py \
  --resume-publication KEY --expected-generation N --attest-quiescent
```

该选项记录操作人员对静默状态的确认；仅回读指标不足以证明已无未处理发布请求。恢复时会重新验证最新的符合条件的已保存候选方案，若再次出现不确定写入，发布保持暂停。

<a name="capture-and-qualify-profiling"></a>

### 采集并验证性能剖析能力

在宣称可用的性能剖析能力之前，需要在实际执行的运行时中验证两个工作节点。Nsight Systems（`nsys`）追踪应用活动，Nsight Compute（`ncu`）采集内核计数器。版本检查只能证明工具存在。`readiness.py` 运行小型 canary（探针），采集 Systems/Compute，检查匹配内核、NVTX 和计数器，并打印 JSON/报告路径。

```bash
cd "$HOME/courses/gpu-fundamentals"
source tools/course_env.sh 10_compatibility_stack --lab
source /etc/profile.d/99-nsight.sh
srun --nodes=2 --ntasks=2 --ntasks-per-node=1 --gpus-per-task=1 \
  "$COURSE_PYTHON" tools/readiness.py --workload torch
```

要求每个任务仅能看到一个完整 GPU。如果八 GPU 工作节点通过 `nvidia-smi` 暴露其他设备，应由所有者验证设备隔离；仅 `CUDA_VISIBLE_DEVICES` 不足以证明隔离边界。在计划使用性能分析器的每个运行时中重复该检查。共享准备工作完成后，激活原生 CUDA 实验 01 的运行时，并使用 CUDA canary；它用受管理的工具包编译一个很小的内核：

```bash
cd "$HOME/courses/custom-cuda-kernels"
source tools/course_env.sh 01_vector_add --lab
source /etc/profile.d/99-nsight.sh
srun --nodes=2 --ntasks=2 --ntasks-per-node=1 --gpus-per-task=1 \
  "$COURSE_PYTHON" tools/readiness.py --workload cuda
```

对于原生 vLLM，激活准备好的推理服务运行时，使 canary 使用引擎的 PyTorch 及相关库：

```bash
cd "$HOME/courses/llm-inference"
source tools/course_env.sh 30_engine_profile --lab
source /etc/profile.d/99-nsight.sh
srun --nodes=2 --ntasks=2 --ntasks-per-node=1 --gpus-per-task=1 \
  "$COURSE_PYTHON" tools/readiness.py --workload torch
```

这些检查证明选定运行时中小规模采集可用，不代表完整模型服务或每个内核通过验证。切换运行时之前保存每对结果路径，并从所属课程目录发布该对结果。可选容器变体需要所属实验各自的运行时和采集检查；原生环境通过验证并不意味着容器通过验证。

```bash
"$COURSE_PUBLISH_PYTHON" tools/publish_results.py --lab environment_readiness \
  --baseline "${WORKER_ONE_RESULT:?first worker JSON path}" \
  --candidate "${WORKER_TWO_RESULT:?second worker JSON path}" \
  --expected-generation "${COMPARISON_GENERATION:?0 initially; otherwise reviewed generation}"
```

在 Grafana 中打开 **Environment readiness（环境就绪）**，要求匹配的发布代数。检查两个工作节点 canary 结果中的内核、NVTX 和 Compute 计数器。独立就绪检查将报告保存在打印的私有路径；自动查看器交付适用于实验 `sbatch` 执行器。应在每个所需运行时中启动新的性能剖析实验作业，验证浏览器查看能力。

关于性能分析器选择、原生选项、NVTX 区间和报告解释，参考 [GPU 性能工具](gpu-performance-tools--COURSE.md)。缺少工具、权限拒绝、超时或缺失/空的原生报告会导致阶段失败并阻止后续阶段。保留失败作业证据，通过所属准备或管理路径修复运行时、权限后提交新作业。切勿仅凭报告非空就认为已采集到实验所测量的工作。

<a name="check-specialized-runtimes-in-the-labs"></a>

### 在实验中检查专用运行时

使用统一设置命令完成[实验准备](#lab-preparation)，检查完成摘要后，按照所属实验验证其运行时在已分配硬件上是否有效：

- [推理服务](llm-inference--README.md#serving-runtime-preparation)：原生 vLLM/AIPerf 和固定模型；TensorRT-LLM 是可选容器变体。
- [CUDA 实验 13](custom-cuda-kernels--reference--labs--13_h100_preflight.md)：受管理的原生工具包、已编译的 SM90/SM90a 二进制文件、CUTLASS 及设备检查。
- [训练实验 22](llm-training--reference--labs--22_transformer_engine_fp8.md)：独立 Transformer Engine 环境和 FP8 数值检查。
- [高级实验运行时准备](advanced-gpu-communication--README.md#runtime-preparation)：Fabric、集合通信及厂商运行时验证。

<a name="optional-agent-assisted-runs"></a>

### 可选的代理辅助运行

在工作站的 `courses/` 目录中安装项目作用域内的 skill：

```bash
npx --yes skills add ./skills/run-labs -a codex --yes
```

此可选命令要求 Node.js/npm。第一个 `--yes` 跳过 npm 提示，最后一个跳过 skill 向导。不要添加 `--global`；Claude 使用 `-a claude-code`。在已通过完整验证的环境中，`$run-labs run --course gpu-fundamentals` 运行两种工作负载预设并采集经过验证的证据。[run-labs skill](../skills/run-labs/SKILL.md) 验证已准备的运行时，负责恢复、继续执行和实验专用配方。使用该工作流进行一系列实验的选择及恢复。

<a name="browsing-grafana-and-nsight-profilers"></a>

## 浏览 Grafana 与 Nsight 性能分析器

<a name="connect-from-your-workstation"></a>

### 从工作站连接

一次性设置过程中，使用上文选定的配置和目标运行以下命令。之后在新终端访问时，复用相同设置值。命令会检查已安装服务并打印连接说明：

```bash
nebius-cxcli grafana show --config "$CLUSTER_CONFIG" --target "$CLUSTER_TARGET"
nebius-cxcli soperator profiling show "$CLUSTER_CONFIG" --target "$CLUSTER_TARGET"
```

1. 将每条打印出来的 `kubectl port-forward` 命令复制到独立的工作站终端并保持其运行：Grafana 一个终端，每个 Nsight 查看器各一个终端。保留每个 Nsight 查看器提供的显式集群选择、环回地址和 HTTP/TURN 两种端口映射。
2. 在另一个终端中运行打印出来的密码检索命令。Grafana 有自己的凭据，两个 Nsight 查看器共享性能剖析密码。请确保显示的密码不被泄露。
3. 在浏览器打开 cxcli 打印的 URL。使用打印的 Grafana 用户名及安装时选择的 Nsight 用户名（默认为 `admin`）。

`show` 命令打印说明，不会启动转发或显示密码。它要求访问集群及其凭据 Secrets。如果服务不可用，先解决报告的设置问题再继续。如果一个转发退出，重新运行 `show` 并再次启动打印的命令；所选 Pod 终止时转发结束。参见 [kubectl port-forward 参考文档](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_port-forward/)。

<a name="browse-grafana"></a>

### 浏览 Grafana

打开 **Dashboards → course-<course-name>**，然后打开实验仪表板或 **Environment readiness**。若不存在，[导入当前仪表板](#import-course-dashboards)。选择你自己的工作区、课程安装实例、工作负载和实验配置。

- **Latest results（最新结果）**：每个受支持配置最新的成功、未开启剖析的运行；独立试验彼此保持独立。
- **Diagnostics and run status（诊断与运行状态）**：阶段结果及声明的诊断测量。
- **Selected comparison（选择的对比）**：显式选择的基线与候选方案；检查两个槽位的正确性及发布代数。

检查源作业及完成时间，将遥测时间窗口设为实验时间区间。结合选择 GPU 工作节点和本地 GPU 索引。配置后缀表示节点数（`n`）、任务数（`t`）、每任务 GPU 数（`g`）、每任务 CPU 数（`c`），在适用时还有每节点工作进程数（`w`）。采样遥测提供上下文，未开启剖析的测量决定性能。

<a name="browse-nsight-compute-and-systems"></a>

### 浏览 Nsight Compute 和 Systems

**登录节点：**提交实验性能剖析命令。每个成功的剖析阶段自动将已完成的原生报告交付到已安装的查看器目录，并在作业日志打印 `Nsight report: /mnt/reports/...`。无须运行复制命令或额外导出。执行器从 cxcli 安装元数据中发现已配置目标位置；`/data/nsight-reports` 只是默认的生产端根目录。

剖析阶段自动激活已安装的受管理性能分析器环境，包括非登录的批处理 shell。学习者不需要 source 配置文件或修改 `PATH`；准备好的 Python 和原生工具链保持选中状态。

完整阶段通过验证后，副本才会对既有查看器受众开放读取。私有原始文件、测量值及日志保留在准确的作业目录下。嵌套工作节点和 rank 路径保持原样。

作业 `result.json` 将 `viewer_delivery` 与采集状态及 Grafana `publication` 分开记录。交付失败使作业失败，但保留成功采集的报告。如果之后 Compute 失败，之前完成的 Systems 报告交付仍可用。`unconfirmed` 交付会阻止后续采集，需要操作人员检查；不要仅凭采集成功就假定报告可访问。

如果查看器预检查失败，操作人员需要再次运行已有的性能分析器安装命令，解决其存储或权限诊断问题，再提交新剖析作业。新安装根目录设置 sticky 位且共享；现有不安全目录需要操作人员进行有范围的迁移。课程作业绝不会更改这些权限。正常未开启剖析的作业不需要安装查看器。

使用上述取得的安装用户名和共享密码登录打印的各个 Nsight URL。在 Compute 中打开所打印的 `/mnt/reports` 下 `.ncu-rep` 路径，检查实验指定的内核及计数器。在 Systems 中打开所打印的 `.nsys-rep`，展开进程树、CUDA stream 和 NVTX 行，将视图缩放到测量区间。按照实验检查步骤操作；仅有初始化活动不能证明已采集到实验内容。

© 2026 Nebius B.V.。按 [Apache License 2.0](../../LICENSE) 许可的免费教育材料。

