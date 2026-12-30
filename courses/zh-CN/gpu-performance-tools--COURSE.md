> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/gpu-performance-tools/COURSE.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。｜[中文目录版](gpu-performance-tools/COURSE.md)

<a name="gpu-performance-tools"></a>

# GPU 性能工具

本课程介绍 GPU 实践课程所用的原生命令及证据。你将学习如何阅读 Slurm 作业、选择性能分析器，并解读时间线、内核计数器、算子摘要和仪表板指标。

建议在 Soperator 之后阅读本课程，再学习 [GPU 性能工程中的 PyTorch](pytorch-gpu-performance-engineering/COURSE.md)，然后进入 GPU 基础与实践实验。掌握基础 Linux 知识、能够阅读简短 Python 示例即可；不需要先学习 GPU 基础。开展实践课程时，可以随时回到此处查询命令和选项的含义。

本参考课程不包含实验或练习，阅读时无需运行集群。具体实验命令请参考相应实践课程，环境准备请参考共享[实验指南](lab-guide.md#lab-preparation)。本课程插图采用合成数据解释概念，而非实际测量结果。

<a name="1-choose-evidence-and-read-native-jobs"></a>

## 1. 选择证据与阅读原生作业

<a name="objective"></a>

### 目标

区分工作负载规模、性能剖析和性能测量；解释原生 Slurm 进程执行流程。

<a name="how-it-works"></a>

### 工作原理

性能分析器会在工作负载执行时记录应用活动。插桩及内核重放可能改变执行耗时。因此应先建立正确、未开启性能剖析的基线。另行采集数据来研究具体问题，再重复未开启性能剖析的原始测量，以判断修改是否有效。

![基于测量的优化闭环](../gpu-performance-tools/reference/diagrams/tools-measurement-loop.svg)

`--workload small|large` 选择问题规模。每个实验有一个 `.sbatch` 文件；`--profiler` 决定其中运行什么操作。原生 Slurm 与 NVIDIA 命令仍直接保存在该文件中。

| 性能分析器选项 | 执行内容 |
| --- | --- |
| 省略或 `none` | 只运行正常实验。 |
| `nsys` | 只运行受支持的 Systems 诊断。 |
| `ncu` | 只运行受支持的 Compute 诊断。 |
| `all` | 分别在新进程中先运行受支持的 Systems，再运行 Compute；不执行正常实验。 |

`all` 会把不受支持的工具记为跳过，并给出原因。若两个工具都不适用，则记录跳过结果，而不运行工作负载。显式请求不受支持的工具会失败。执行、超时、权限、报告或清理失败都会阻止后续阶段。开始另一轮采集之前，必须停止服务端。

用于教授性能分析器的实验在正常执行时保留其内置 PyTorch 采集器，外部采集时则关闭它。因此，这些实验的正常计时仍受插桩影响。可选 CUDA 及双节点采集会记录其实际范围；分布式梯度重叠实验中的 Compute 使用本地反向传播辅助程序。不能为了让诊断成功而悄悄改变显式指定的 `--device cpu` 或拓扑。

```bash
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small --profiler nsys
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small --profiler ncu
```

`sbatch` 提交作业并申请资源分配。文件顶部的 `#SBATCH` 行描述作业资源。`srun` 在该资源分配内启动一个作业步骤。一次 `srun python labs/example.py ...` 会为每个任务启动一个 Python 程序，而不是运行周边文档提及的所有 Python 文件。不同的 `srun` 命令创建不同的步骤；若实验需要多个程序，应使用顺序命令或显式并发的步骤。

| Slurm 或 shell 选项 | 本系列课程中的含义 |
| --- | --- |
| `--nodes`, `--ntasks`, `--ntasks-per-node` | 分配节点及进程；分布式作业明确记录进程布局。 |
| `--gpus-per-node` | 为作业在每个节点上分配指定数量的 GPU。 |
| `--gpus-per-task` | 为每个已启动的任务分配 GPU；只有分区名称并不意味着已分配 GPU。 |
| `--cpus-per-task`, `--mem`, `--time` | 作业或步骤的 CPU、内存及实际经过时间限制。 |
| `--kill-on-bad-exit=1` | 一个任务失败时终止同组其他任务。 |
| `--no-requeue` | 不自动重启同一个作业；重试需要一个新的作业 ID。 |
| `--output`, `--error` | 调度器标准输出和标准错误文件。`%j` 展开为作业 ID；`%J` 包含步骤，`%t` 标识任务。提交前必须存在父目录。 |
| `--parsable` | 以机器可读的形式返回作业 ID，便于编排一系列实验。 |
| `--` | 对支持该约定的命令，表示选项到此结束，不代表“运行另一个脚本”。后面的内容属于该命令的位置参数。 |
| `"$@"` | 将本脚本剩余参数作为独立、受引号保护的参数转发。 |

作业资源请求与步骤资源请求的作用域不同。批处理脚本预留可选择的最大资源分配；显式使用 `srun --nodes=1 --ntasks=1 --cpus-per-task=8 --gpus-per-task=1` 将较小的步骤限制在实际所需资源内。CPU 步骤使用 `--gres=none`。多步骤作业需要区分这些范围。`#SBATCH` 指令中的 shell 变量不会展开；应从课程目录提交作业，以正确解析相对源码路径及输出路径。

在 `results/LAB/jobs/JOB_ID/result.json` 中查看作业摘要。原始输出隔离在 `results/LAB/jobs/JOB_ID/stages/STAGE/{results,profiles,logs,artifacts}` 下。调度器日志仍是 `results/LAB/logs/JOB_ID.out` 与 `.err`。共享环境准备负责创建父目录，作业独占创建自己的私有目录。不会根据“最新文件”规则选择已有文件。

诊断命令采用 `timeout --signal=TERM --kill-after=15s 900s`：900 秒后发送 TERM，必要时再等待 15 秒后发送 KILL，以限制进程的生命周期。性能分析器采集时长限制的是采集过程，而非整个应用的生命周期。启动器也限制每个阶段的耗时，并额外预留清理时间和 60 秒用于最终 JSON 更新。如果调度器时间限制会缩短选定的阶段序列，启动器将拒绝执行。

<a name="mental-model"></a>

### 思维模型

正常作业测量结果，诊断作业帮助解释结果。每个作业拥有独立的证据。

<a name="2-nsight-systems-and-nvtx-regions"></a>

## 2. Nsight Systems 与 NVTX 区间

<a name="objective-1"></a>

### 目标

阅读时间线，理解命名区间、采集边界和每个 Systems 选项。

<a name="how-it-works-1"></a>

### 工作原理

**Nsight Systems** 记录时间线，包括 CPU 活动、CUDA 调用、内存复制、GPU 内核和通信等。每一行表示一种活动；其在时间轴上的位置说明发生时间。CUDA 是 CPU 用来提交 GPU 工作的软件接口。内核是运行在 GPU 上的函数。NVTX 为应用提供标签，后文将解释。

考虑一个请求：在 CPU 上准备输入，将输入复制到 GPU，运行内核，再取回答案。示例中 CPU 在 0–2 毫秒（ms）准备数据，输入复制占用 2–3 ms，内核运行占用 3–6 ms，输出复制占用 6–7 ms。内核耗时 3 ms，整个请求耗时 7 ms。若其他开销不变，把内核速度提高一倍，会将该示例请求缩短到 5.5 ms，而不是使请求总时间减半。

![观察 CPU 工作、复制和 GPU 内核](../gpu-performance-tools/reference/diagrams/tools-systems-timeline.svg)

按照毫秒刻度从左向右阅读时间线。上方一行显示 CPU 活动，下方一行显示 GPU 内核和复制（`In` 为输入复制，`Out` 为输出复制）。每个方框覆盖对应活动的时间区间。斜箭头把短暂的主机端启动操作与其提交的内核关联起来；箭头表示关联关系，而不是一段耗时。CPU 可以在输入复制尚未结束时提交内核，但图中的内核要等待该复制完成。主机端启动是短暂的提交操作，而非整个 GPU 执行过程。在 Systems 中，选中请求区间，展开 CUDA API 和 GPU 行，沿启动关联关系定位内核。较长的 CPU 区间可能是在执行、提交或等待工作；应检查调用内容后再确定原因。GPU 活动重叠能够证明并发存在，但是否有收益取决于它们的依赖关系和端到端结果。本示例故意串行执行 GPU 操作，复制与内核并不重叠。

Systems 作业包含类似如下形式的命令；实际应用、报告路径及资源请求视具体实验而定：

```bash
nsys profile --trace=cuda,nvtx,osrt \
  --cuda-trace-scope=process-tree --sample=none --cpuctxsw=none \
  --discard-environment=true --force-overwrite=false \
  --duration=300 --kill=none --wait=all \
  --output "$REPORT_PREFIX" python labs/example.py --workload small
```

| Systems 选项 | 含义与所选行为 |
| --- | --- |
| `profile` | 启动应用并采集报告。 |
| `--trace=cuda,nvtx,osrt` | 采集 CUDA 活动、应用注解和操作系统运行时调用。部分通信作业也启用 `nccl` 或 `ucx` 以分析对应库。 |
| `--cuda-trace-scope=process-tree` | 包含已启动进程树中的 CUDA 活动。 |
| `--sample=none` | 禁用 CPU 指令指针采样；CUDA 与 NVTX 追踪仍然开启。 |
| `--cpuctxsw=none` | 禁用 CPU 上下文切换追踪，减少无关数据及开销。 |
| `--discard-environment=true` | 不在报告中包含环境变量；不会清除应用环境。 |
| `--force-overwrite=false` | 拒绝覆盖已有报告。 |
| `--duration=300` | 限制追踪采集时长为 300 秒。如果待研究的工作发生得更晚，报告可能不完整。 |
| `--kill=none` | 不因采集结束而终止应用。 |
| `--wait=all` | 等待应用及其子进程，包括已被重新指定父进程的子进程。 |
| `--wait=primary` | 仅用于受控的长生命周期服务实验；等待启动的主进程，协调器负责服务清理。 |
| `--output` | 报告前缀；Systems 追加 `.nsys-rep`。`%p` 展开为进程 ID，`%q{NAME}` 展开为环境变量，用于隔离作业、步骤与工作进程。 |
| `--trace-fork-before-exec=true` | 包含服务端进程树中 fork 和 exec 之间的活动。 |
| `--cuda-graph-trace=node` | 追踪单个 CUDA Graph 节点；增加细节，也增加开销。 |
| `--capture-range=cudaProfilerApi` | 在应用调用 CUDA profiler API 时开始采集。 |
| `--capture-range-end=stop` | API 控制的区间结束时停止采集。 |
| `--flush-on-cudaprofilerstop=false` | 服务端专用控制：延迟到受控关闭时刷新，而不是每次 stop 调用时刷新。 |

`env -u DEBUGINFOD_URLS` 移除本次命令的远端调试符号服务器设置，避免等待外部符号下载。原生服务端作业使用已确认接收的 `POST /start_profile` 和 `/stop_profile` 请求。vLLM 的 `--profiler-config.profiler cuda` 选择 CUDA profiler API 控制；它是应用选项，不是 Nsight 选项。作业在关闭后检查原生报告是否非空。

在 Nsight Systems 中打开 `.nsys-rep`，将 NVTX、CUDA API、内核、复制和通信行关联起来。`nsys stats REPORT.nsys-rep` 打印原生摘要；仅凭摘要无法确定主机端工作与 GPU 执行在哪里发生重叠。

**测量区间**是应用中选定用于观察的部分。NVIDIA 的 NVTX range 为这些区间提供显式名称，但命名并不会自动启动计时器或限制所有采集。Systems 可以显示区间，Compute 可以选择其内启动的内核。将 `course_measure` 放在预热后，并另行采用能够识别执行完成边界的计时方式。

**NVTX（NVIDIA Tools Extension Library）** 是 NVIDIA 的注解 API，通过函数调用为应用活动附加自定义名称。**marker（标记）**标注某个时刻，例如“输入已就绪”。**range（区间）**标注从开始到结束的一段时间，例如“提交前向传播”。嵌套区间表示较小操作属于更大的步骤。Nsight Systems 将这些注解和 CUDA 活动一起显示；Nsight Compute 可以利用命名区间选择其中启动的内核。NVTX 为工具提供上下文，本身并不采集 GPU 计数器。

以下简短示例使用课程实验中已有的 PyTorch NVTX 接口，需要支持 CUDA 的 PyTorch 运行时和 GPU。它仅用于说明诊断过程，并非基准测试或新的实验命令。注解计算开始前，输入已经位于 GPU 显存中。

```python
import torch
from torch.cuda import nvtx

x = torch.randn(1024, 1024, device="cuda")
torch.cuda.synchronize()  # Finish input creation before this example.
nvtx.mark("input_ready")

with nvtx.range("step"):
    with nvtx.range("square"):
        y = x * x
    nvtx.mark("square_submitted")
    with nvtx.range("reduce"):
        total = y.sum()
    with nvtx.range("wait_for_result"):
        torch.cuda.synchronize()

nvtx.mark("result_ready")
```

`with` 块负责开启和关闭区间，即使 Python 抛出异常也是如此。`nvtx.mark(...)` 记录某个时刻，不开启区间。`square` 和 `reduce` 区间包围提交 GPU 工作的 CPU 调用，可能在对应内核执行结束前就结束。`wait_for_result` 中显式调用 `torch.cuda.synchronize()` 会使 CPU 等待，而 NVTX 本身不会。成功运行时，最终标记位于 GPU 完成之后。标量 `total` 仍位于 GPU 显存中：等待并没有将其复制到 CPU。

![关联 NVTX 标记、区间与 GPU 完成](../gpu-performance-tools/reference/diagrams/tools-nvtx-ranges.svg)

从左向右阅读示意图。菱形表示时刻，方框表示区间；宽度表示相对顺序而非实测时间。上方一行是 CPU 的 `step` 区间及其嵌套区间，下方一行是已提交的 GPU 内核。蓝色虚线箭头连接提交与执行，琥珀色虚线箭头连接 GPU 完成与显式等待返回。`square_submitted` 标记出现在 square 内核完成之前，`result_ready` 则出现在等待返回且 `step` 结束之后。

这些命名体现了以下实践能力：

- **找到事件：** 在 Systems 中搜索 `input_ready` 或 `result_ready`，定位请求边界。marker 没有时长，不是计时器。
- **组织工作：** 展开 `step`，查看嵌套的 `square`、`reduce` 和 `wait_for_result` 区间，将高级操作与提交它的代码关联起来。
- **解释等待：** 将 `square_submitted` 与相应的 GPU 内核以及 `wait_for_result` 比较。短暂的提交区间之后出现漫长等待，说明 Python 调用快不代表 GPU 返回结果快。
- **聚焦采集：** 将 `square` 作为 Compute 采集的 NVTX 区间，选择其中启动的乘法内核，排除 `reduce` 中启动的内核。对于这些 push/pop 区间，Compute 选择器为 `--nvtx --nvtx-include 'square/'`；末尾的斜杠表示 push/pop 区间。如果区间启动多个内核，结合实验的内核名称和启动次数控制使用。选择器只筛选剖析对象，不改变计算。

一个区间的 CPU 时长不自动等于 GPU 执行时长。设备侧计时应使用关联的 GPU 活动或 CUDA event。课程采集路径也会标注 `course_warmup`、`course_measure` 以及完整的 `lab_workload` 等阶段；GPU 基础实验 01 为包含传输的诊断运行添加 `h2d_inputs`、`gpu_expression` 和 `d2h_output`。共享课程注解在采集时启用，在纯净验收计时中不包含其包装逻辑的开销。

<a name="mental-model-1"></a>

### 思维模型

NVTX 提供应用上下文。Systems 显示时间和关联关系；单纯添加注解不会同步 CUDA。

<a name="3-nsight-compute-kernel-analysis"></a>

## 3. Nsight Compute 内核分析

<a name="objective-2"></a>

### 目标

选择具有代表性的被测内核，理解重放、计数器统计模块和每个 Compute 选项。

<a name="how-it-works-2"></a>

### 工作原理

**Nsight Compute** 为选定的 GPU 内核采集硬件计数器。计数器描述硬件执行的工作，例如传输的字节数或执行的指令数。工具常常重放内核以采集不同组的计数器，因此这种采集属于带额外开销的诊断实验。

假设 Systems 识别出向量加法内核是主要 GPU 开销。打开其 Compute 报告，查看 **Speed Of Light**（吞吐量相对于设备所支持的峰值速率）、**Memory Workload Analysis**（内存流量和缓存行为）以及 **Occupancy**（驻留线程束）。线程束（warp）是一组 GPU 线程；占用率（occupancy）表示活跃的驻留线程束占 SM 所支持最大驻留线程束数量的比例。SM（流式多处理器）是调度这些线程束的硬件单元。

![将内核报告作为假设的证据](../gpu-performance-tools/reference/diagrams/tools-compute-report.svg)

从左侧计数器读到右侧调查。合成报告显示内存吞吐量为峰值的 80%，计算吞吐量为 20%，实现的占用率为 50%。这三个比率含义不同，相加并非 100%。箭头表示计数器为提出假设提供依据。前两个指标表明，应先调查内存流量，而不是先增加算术并行度。宣布内存瓶颈之前，检查实际字节数、访问模式和工作负载规模。仅凭占用率不能判断性能：提高占用率可能没有改变内存流量。更改一个相关控制变量，并重复未开启剖析的基准测试，以验证预测。无法获得计数器权限意味着缺乏证据，并不意味着计数器为零。使用实验支持的单内核采集；绝不能把整个分布式集合通信或正在提供服务的工作负载作为普通内核实验进行重放。

| Compute 选项 | 含义与所选行为 |
| --- | --- |
| `--target-processes all` | 包含已启动工作负载中受支持的子进程。 |
| `--nvtx` | 启用基于 NVTX 的筛选。 |
| `--nvtx-include course_measure/` | 选择此 push/pop 区间内启动的内核；末尾斜杠表示 push/pop 区间。 |
| `--kernel-name-base demangled` | 匹配易读的 C++ 内核名称。 |
| `--rename-kernels off` | 保留记录的内核名称，不应用重命名规则。 |
| `--kernel-name "regex:PATTERN"` | 选择 Systems 中识别出的被测内核。提交 Compute 作业前将 `COURSE_PROFILE_KERNEL` 设置为相应模式。 |
| `--launch-count 1` | 采集一个匹配的启动实例，降低重放开销。预热应在选定区间外完成。 |
| `--set basic` | 从基础采集集合开始。 |
| `--section SpeedOfLight` | 增加相对于硬件限制的吞吐量指标。 |
| `--section MemoryWorkloadAnalysis` | 增加内存流量与缓存证据。 |
| `--section Occupancy` | 增加线程束驻留及资源限制证据。 |
| `--clock-control none` | 不要求 Compute 锁定 GPU 时钟；记录实际运行条件。 |
| 省略 `--force-overwrite` | 拒绝覆盖已有报告（默认行为）。 |
| `--export` | 保存 `.ncu-rep` 报告，使用唯一的作业/步骤/进程前缀。 |
| `--config-file off` | 分布式实验的本地辅助程序忽略用户配置文件，以实现可复现的选择行为。 |
| `--nvtx-push-pop-scope process` | 在进程作用域内解释辅助程序的 push/pop 区间。 |
| `--replay-mode kernel` | 重放选定内核，采集所需的各组计数器。 |
| `--kill no` | 不因已采集到选定的启动实例而终止应用。 |
| `--import` | 读取已有报告，不重新运行工作负载。 |

Compute 的 `--force-overwrite` 是一个不带值的开关。在其后添加 `false` 会将该参数识别为要启动的应用；省略此开关即可保护已有报告不被覆盖。

在 Nsight Compute 中打开 `.ncu-rep`，或者使用 `ncu --import REPORT.ncu-rep`。采集可能需要多次执行，并改变缓存或设备状态。报告中的内核时间以及重放过程中应用的实际经过时间，不能替代未开启性能剖析的基准测试。课程不会重放分布式集合通信或在线服务；受支持的分布式示例使用独立的单进程辅助程序。

<a name="mental-model-2"></a>

### 思维模型

利用计数器检验有关内核的假设；在独立、未开启剖析的运行中验证性能影响。

<a name="4-pytorch-operator-profiling"></a>

## 4. PyTorch 算子性能剖析

<a name="objective-3"></a>

### 目标

将框架算子与设备工作关联起来，同时避免将性能分析器开销计入性能结论。

<a name="how-it-works-3"></a>

### 工作原理

**张量（tensor）**保存具有形状的数值数据，例如向量或矩阵。**算子（operator）**对张量执行某种计算，例如加法或矩阵乘法。

**PyTorch profiler** 将框架算子与 CPU 活动和 CUDA 工作关联起来。当问题从张量/算子层面出发时，使用它：哪种操作启动了工作？哪些形状重要？哪些算子产生了设备活动？Systems 提供更广泛的进程时间线，Compute 提供选定内核的计数器。

对于 CUDA 操作，沿着 CPU 算子调用追踪它提交的 GPU 工作。一个算子可以启动多个内核。同一次采集可以查看重复事件的汇总，也可以查看保持事件顺序的时间线。

![将算子关联到 GPU 工作与两种剖析视图](../gpu-performance-tools/reference/diagrams/tools-operator-profile.svg)

```python
with torch.profiler.profile(
    activities=[torch.profiler.ProfilerActivity.CPU,
                torch.profiler.ProfilerActivity.CUDA],
    record_shapes=True,
) as profiler:
    for _ in range(measured_steps):
        output = model(inputs)
        profiler.step()
print(profiler.key_averages().table(sort_by="self_cuda_time_total", row_limit=10))
```

这是一个解释性片段：进入上下文前先创建输入并完成预热。GPU 基础实验 08 提供完整的可运行程序。

| PyTorch 设置或方法 | 含义 |
| --- | --- |
| `activities` | 选择 CPU 算子事件和 CUDA 活动。CUDA 采集需要受支持的 CUDA 运行时。 |
| `record_shapes=True` | 记录用于算子分析的输入形状；会增加开销，并可能影响张量生命周期。 |
| `step()` | 推进性能分析器的逻辑步骤，包括已配置的调度计划。 |
| `key_averages()` | 聚合重复算子事件；聚合会丢失时间线中可见的顺序。 |
| `table(sort_by=..., row_limit=10)` | 对摘要排序并显示十行；self-time 列不包含嵌套的子事件耗时。 |
| `export_chrome_trace(PATH)` | 导出可供兼容时间线查看器使用的追踪文件；选择由新作业独占的路径。 |

实验 08 的正常作业本身就是 PyTorch 诊断。其外部 Systems/Compute 作业传入 `--external-only`，关闭内嵌性能分析器，以免两个性能分析器相互争用。三者均产生诊断证据。性能比较应使用独立的正常计时实验；聚合后的算子表并不是端到端延迟测量。

<a name="mental-model-3"></a>

### 思维模型

算子摘要用于解释框架工作，时间线保留顺序，但两者都无法消除性能剖析开销。

<a name="5-grafana-and-victoriametrics"></a>

## 5. Grafana 与 VictoriaMetrics

<a name="objective-4"></a>

### 目标

追踪指标从采集到查询的路径，并结合采样遥测数据解读基准测试结果。

<a name="how-it-works-4"></a>

### 工作原理

**Grafana** 查询数据源，将返回结果组织为面板，例如数字、表格或时间序列图。在本系列课程中，已完成的基准测试摘要与采样获得的 GPU/节点遥测数据通过不同路径到达指标数据源。结果 JSON 文件仍是权威的实验记录。Grafana 帮助比较选定结果，并检查这些结果周边的运行条件。

选择课程和实验仪表板、持久化工作区、工作负载规模、GPU 标识以及实验时间区间。将 `small` 和 `large` 作为不同工作负载处理。在这个合成示例中，基线与候选方案均通过正确性检查且输入等价，中位耗时分别为 8 ms 和 6 ms。候选方案耗时降低 25%，即 `(8 - 6) / 8`。多次未开启剖析的运行及其波动情况决定这个差异是否可信。

![区分选定的基准测试结果与采样遥测数据](../gpu-performance-tools/reference/diagrams/tools-grafana-panels.svg)

左侧面板展示选定且已完成的一对实验，两者均通过正确性检查。右侧图表展示随时间采样的 GPU 利用率，较早样本在左、较晚样本在右。图中的点代表观测数据，而非单个内核。将两种视图并排，有助于比较实验结果与设备运行条件，但无法证实因果关系。短暂的内核可能在两个采样点之间运行，所以空白或低利用率区间不能替代基准测试计时器或 Systems 追踪。摘要面板中的选定实验对独立于时间选择器；改变时间区间会更改遥测视图，不会改变占据基线和候选方案槽位的结果。只有在显式发布新且已验证的实验对之后，这些槽位才会改变。在共享 GPU 上观察到的活动只能说明相关性，直到确认是哪个工作负载引起的活动。

部署的指标采集和查询路径各有职责。NVIDIA Data Center GPU Manager（DCGM）和节点 exporter 暴露采样得到的 GPU/节点遥测数据。课程发布程序验证所选结果 JSON，通过 Pushgateway 暴露基准测试 gauge 指标。VMAgent 抓取这些端点，并将样本写入 VictoriaMetrics。Grafana 使用其数据源查询已存储的样本，并在面板中展示返回的数据。

![将指标采集到存储系统，再查询生成面板](../gpu-performance-tools/reference/diagrams/tools-metrics-paths.svg)

在采集路径中，蓝色箭头沿样本流向；VMAgent 主动发起两次抓取。在查询路径中，绿色箭头区分查询请求和返回数据。两个 VictoriaMetrics 方框指的是同一个存储系统。Grafana 本身不抓取 GPU，也不采集这些结果。

现有 Grafana 数据源使用 Prometheus 类型，并指向 VictoriaMetrics 的 Prometheus 兼容 API。导入时将仪表板中名为 `course-soperator-metrics` 的符号化数据源映射到发现的数据源。其后端 URL 和凭据应保存在部署受保护的配置中。共享实验指南负责数据源发现及设置，本节不安装或修改基础设施。

在 Grafana Explore 中，选择该数据源，指定准确的工作区与工作负载，查询已发布的结果：

```promql
course_lab_resident_duration_seconds{
  course="gpu-fundamentals", lab="01_cpu_gpu_crossover",
  workspace="YOUR_WORKSPACE", profile="small", slot="baseline"
} @ now()
```

`profile` 是已有存储中的工作负载标签；实际运行 CLI 使用的是 `--workload`。结果 schema 和指标标签保持不变。`slot` 选择显式发布的基线或候选方案，而不是最新完成的作业。当一个实验包含多种张量规模时，应检查 `case` 标签。即使源 JSON 以毫秒记录时长，duration gauge 指标的单位仍为秒。

对于采样得到的利用率，使用课程仪表板中发现的 GPU 标签名称及准确的工作节点/GPU 标识：

```promql
DCGM_FI_DEV_GPU_UTIL{Hostname="YOUR_WORKER",gpu="0"}
```

该指标是百分比。选择实验开始/结束的 UTC 时间区间，检查采样分辨率，并验证哪个工作负载实际占用该设备。缺失样本是未知而非零。仅数据源连接成功并不能证明正确的 exporter、作业、标签或结果版本已到达存储系统。

<a name="mental-model-4"></a>

### 思维模型

Exporter 与发布程序产生观测数据；VMAgent 转发它们，VictoriaMetrics 存储它们，而 Grafana 查询它们。

