# P102-100 家庭 GPU 学习适配版

本目录仅用于 `zh-CN-p102` 分支的家庭 GPU 实践。原版课程进度、原始 H100/H200 源码、中文网页不变。同一实验保留原编号和独立正确性检查，不把 SM61/FP32 的结果冒充 SM90/BF16 的原课验收。

## 当前状态（2026-12-30）

- 环境：P102-100，SM61，CUDA 12.9，驱动 R580；nvcc C++20，利用已安装的旧版 Nsight Systems 所带的 NVTX3 头文件。
- 已在真实 P102 单卡通过 9 个完整机制的原生 CUDA small 和 large 实验（01–07、11、12），以及 2 个部分机制（08、09）。08 不具备硬件 cp.async，09 仅运行真实 cuBLAS SGEMM 和 bias/ReLU 基线路径，CUTLASS Sm80 fused epilogue 未执行。
- 推理 27 分页 KV、28 连续批处理和 36 KV 分层留存的纯 CPU 模型均已在家用机器实测通过，不依赖 PyTorch/GPU。
- PyTorch CUDA 12.6 的候选版本是 2.14.0+cu126。2026-12-30：cuDNN 9.10.2.21 已装入隔离环境，但安装器在 nvidia-cusparselt-cu12 0.7.1（287.2 MB）下载时超时（退出码 124），自动回归等待脚本退出码 4，未执行实际 SM61 kernel smoke 或 39 个 Python 小规模候选实验。此为环境下载未完成，不代表 SM61 不兼容；不能将 Python 适配候选视为已运行。
- 全部 110 个实验 ID 已纳入 catalog：51 个单机或 CPU 核心机制（9 native、36 Python、6 CPU，其中有 3 个原 CPU/另有 3 个提取 CPU 机制），8 个部分机制（2 native、6 Python），12 个**仅在两张卡均空闲且 NCCL 兼容后**尝试的单机双卡机制，39 个暂无本地替代实现。71 个候选源已生成检查，Python 语法通过；不是 71 个实际已通过。

## 运行方式

在仓库根目录：

```bash
python3 courses/p102/run.py list
python3 courses/p102/run.py list --module custom-cuda-kernels
# 先做小规模，默认选择物理 GPU1，禁止误用正在占用的 GPU0。
python3 courses/p102/run.py run custom-cuda-kernels 01 --gpus 1
# 可指定 nvcc 12.x 和 NVTX3 头文件目录（不是 CUDA13）。
python3 courses/p102/run.py run custom-cuda-kernels 04 --gpus 1 \
  --cuda-home /usr/local/cuda-12.9 \
  --nvtx-include /usr/local/cuda-12.5/nsight-systems-2024.2.3/target-linux-x64/nvtx/include
# 只生成适配源，不运行；新目录中可以查看和继续修改代码
python3 courses/p102/run.py prepare custom-cuda-kernels 03 /tmp/p102-lab03
# 不需要 GPU/PyTorch 的纯 CPU 模拟
python3 courses/p102/run.py run llm-inference 36
```

每次执行产生一个新的证据目录：`adapter.json`、`run.log`、实际编译或执行的 `labs/` 副本，以及 Python 实验 JSON。请勿将真实设备/结果目录提交 Git。运行器会检查每张目标卡是 P102-100，至少 90% 显存空闲。它在编译后再次检查，仍不是硬件独占调度器。默认 small；large 必须确认内存和运行时间后主动选择。

## Python 部分（候选环境准备）

保留系统 CUDA 12.9，安装隔离环境，不替换驱动/原系统 Python，不运行原课程全量容器准备脚本。官方 legacy CUDA12.6 PyTorch wheel 是候选，安装后要求实际运行 smoke，不可仅检查 CUDA 可见性。若网络不稳定，保留下载缓存并逐步下载；不要在其他应用环境中强行安装。

```bash
python3 -m venv "$HOME/nebius-p102-venv"
"$HOME/nebius-p102-venv/bin/python" -m pip install \
  --index-url https://download.pytorch.org/whl/cu126 'torch==2.14.0+cu126'
CUDA_VISIBLE_DEVICES=1 "$HOME/nebius-p102-venv/bin/python" -c \
  'import torch; print(torch.__version__, torch.version.cuda, torch.cuda.get_arch_list()); print(torch.cuda.get_device_name(), (torch.arange(4,device="cuda")+1).cpu().tolist())'
python3 courses/p102/run.py run gpu-fundamentals 01 --gpus 1 \
  --python "$HOME/nebius-p102-venv/bin/python"
```

- 推理/训练的 HF、LoRA、GRPO 实验需按原课程 requirements 的具体版本另配 Transformers、PEFT、TRL、datasets、accelerate，保留 torch 的 CUDA12.6 固定版本；安装后逐项确认 ABI 与模型 revision。适配版 FP32 不等于 BF16 路径。
- CPU 实验 16/27/28 将原 GPU 预检提取为 CPU 本地机制；16 仍需 Hugging Face 依赖及网络，27/28/36 不需要 PyTorch。CPU 35 与训练32 仍需 PyTorch。
- 两卡可用时才运行 `python3 courses/p102/run.py run advanced-gpu-communication 08 --gpus 0,1 --python ...`。禁止抢占其他任务，不测试真实双节点、NVLink、RDMA；所有双卡结果标记为单机部分覆盖。当前 GPU0 有任务，未实测双卡。
- 现代 Triton 或 torch.compile GPU 编译、vLLM、Hopper cluster 及 FP8 不在 Pascal 的原版 GPU 支持范围。相关知识点仍保留；例如用 CUDA 02/12 学融合、06/07 学分歧和驻留，不宣称是 Triton、Inductor 证据。
- Pascal 不支持现代 Nsight Compute GPU 计数器。本机实测旧版 Nsight Systems 2024.2 能生成非空报告与 20 个 NVTX course_measure 区间，但 CUDA GPU kernel/API trace 数据缺失；Compute Sanitizer memcheck 1 error（GPU debugging features are disabled），未完成真实 memcheck 资格验证。同机 nvprof 12.5.82 明确报告 CMP 不受支持，无 kernel 记录；[NVIDIA 官方列表](https://developer.nvidia.com/ERR_NVCMPGPU)明确包含 P102-100。这不是改普通用户计数器权限即可恢复的功能。数值正确性和 CUDA Event 时间可用，此处不能宣称 CUDA GPU profiling 或 sanitizer 通过。适配器不提供原课程 Grafana、集群、Slurm 资格判定。

## 单元测试与证据边界

```bash
cd courses/p102
python3 -m unittest -v
```

运行器只改造准备出来的源码副本，原始课程不被改写；它不降低结果验收的真实性要求，GPU 预检真实检查 SM61 和执行运算。结果 schema 为 `gpu-course-p102-result/v1`，原课程资格始终为 false。未实测项在 catalog 中是候选，不是通过；不支持的 ID 直接拒绝运行。结果状态 `passed-adapted` 表示通过该次本地改造后的检查；`passed-partial` 表示限定机制。禁止用这些结果作为 H100/H200、CANN 或 GPU 集群的性能结论。
