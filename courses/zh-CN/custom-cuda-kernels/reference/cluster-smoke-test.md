> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/cluster-smoke-test.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="h100-cuda-c-smoke-test"></a>

# H100 CUDA C++ 冒烟测试

**硬件范围：**每个可执行实验使用一张完整、非 MIG 的 GPU。在 H100 上验证必需路径；来自受支持的 H200 替代设备的证据仅适用于观察到的硬件。实验 10 的可选 SM90a 线程块集群在单 GPU 内运行，需要独立验证。

使用 [课程](../COURSE.md) 获取学习顺序。本检查清单验证本地运行时和实验；可选分支不会阻碍更早课程的学习。

完成 [实验指南](../../lab-guide.md#lab-preparation) 中的共享软件准备。检查其完成摘要，在提交之前遵照实验指南中针对失败或硬件跳过情况的指导。将运行时证据保存在相应的私有结果目录中。

1. 记录准备好的受管理 CUDA 13.3.0 工具包和每个实验的构建回执。
2. 验证准备好的 CUTLASS 4.6.1 源代码及原生 SM90 二进制。安装过程执行编译，但不提交 GPU 作业也不运行 CTest。
3. 提交实验 13，确认计算能力 9.0 的一张完整非 MIG H100。
4. 通过单节点启动器运行实验 01–09 与 11–12。
5. 对每个必需的二进制文件运行对应的 `slurm/LAB.sbatch --experiment sanitizer --sanitizer memcheck` 作业；当实验涉及相应行为时，通过相同启动器提交 `racecheck`、`initcheck` 或 `synccheck`。
6. 使用 Nsight Systems 定位路径，然后用 Nsight Compute 对选定的一个内核及一组指标进行分析。
7. 只有通过 CUDA 13.3 SM90a 配置验证后，才启用实验 10。
8. 对已接受的性能候选方案进行独立重复试验，任何未执行配置的实际运行状态仍标记为待验证。

<a name="build-and-correctness-commands"></a>

## 构建与正确性命令

完成共享准备后，从本课程根目录运行。默认安装包含以下可选容器教学练习所需的依赖。提交该作业将在唯一的 `build/run-<build-job-id>` 目录中运行 CTest。原生实验作业使用由安装过程管理的构建。

```bash
python3 tools/validate_course.py
bash slurm/build_and_test.sbatch --help
sbatch slurm/build_and_test.sbatch
```

无论是否进行可选容器练习，都使用已准备好的运行时运行设备及正确性实验：

```bash
sbatch slurm/13_h100_preflight.sbatch
sbatch slurm/01_vector_add.sbatch --workload small
sbatch slurm/02_fused_elementwise.sbatch --workload small
sbatch slurm/03_tiled_transpose.sbatch --workload small
sbatch slurm/04_reduction.sbatch --workload small
sbatch slurm/05_tiled_stencil.sbatch --workload small
sbatch slurm/06_divergence_tail.sbatch --workload small
sbatch slurm/07_resource_sweep.sbatch --workload small
sbatch slurm/08_async_pipeline.sbatch --workload small
sbatch slurm/09_library_epilogue.sbatch --workload small
sbatch slurm/11_residual_rmsnorm.sbatch --workload small
```

每个内核必须在声明的形状和容差下与参考结果一致，包括尾部和边界情况。启动完成不等于输出正确。实验 09 必须执行真实的库/融合尾处理比较；CUTLASS 构建不可用意味着关口受阻，不能作为替代。

实验 08 现在运行四个工作点（每元素 0、8、32 和 128 次 FMA）。其冒烟输入含 4099 个元素，覆盖最后一个不完整分块。CTest 还显式运行零工作量与最大工作量。检查每个工作点的独立 CPU 参考验证以及串行/流水线耗时分布。针对性的 Sanitizer 或性能分析器运行可附加 `--work-iterations 32`（或零来覆盖无计算情况）。参阅 [流水线详细讲解](lab-mechanisms.md)。

<a name="sanitizer-profiler-and-capstone-commands"></a>

## Sanitizer、性能分析器与综合实验命令

为每次性能分析器运行选择新的私有输出前缀。以下用一个内核举例；为每个必需二进制文件重复适用的 Sanitizer 检查。

```bash
sbatch slurm/03_tiled_transpose.sbatch --experiment sanitizer --sanitizer memcheck --workload small
sbatch slurm/03_tiled_transpose.sbatch --experiment sanitizer --sanitizer racecheck --workload small
sbatch slurm/08_async_pipeline.sbatch --experiment sanitizer --sanitizer synccheck --workload small
sbatch slurm/08_async_pipeline.sbatch --experiment sanitizer --sanitizer memcheck --workload small
sbatch slurm/08_async_pipeline.sbatch --experiment sanitizer --sanitizer racecheck --workload small
sbatch slurm/03_tiled_transpose.sbatch --profiler nsys --workload small
sbatch slurm/03_tiled_transpose.sbatch --profiler ncu --workload small
sbatch slurm/12_capstone.sbatch --experiment trials --workload small
```

要求相关 Sanitizer 错误为零。性能分析器缺失或没有计数器权限意味着尚未收集该证据。未插桩的计时分布与性能分析分开保存，并进行至少三次独立综合实验运行。可选的集群/SM90a 练习需要独立的已验证构建及架构说明；它们不计入核心指导课时总数。

<a name="optional-thread-block-cluster-qualification"></a>

## 可选线程块集群验证

[实验 10：验证可选的线程块集群启动](labs/10_hopper_cluster.md) 验证安装过程管理的 SM90a 目标。将其执行证据与原生工具包标识和必需的 SM90 套件分开保存。

