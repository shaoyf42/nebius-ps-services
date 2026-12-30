# P102-100 家庭 GPU 学习适配版

本目录仅用于 `zh-CN-p102` 分支的家庭 GPU 实践。原版课程进度、原始 H100/H200 源码、中文网页不变。同一实验保留原编号和独立正确性检查，不把 SM61/FP32 的结果冒充 SM90/BF16 的原课验收。

## 当前状态（2026-12-30）

- 环境：P102-100，SM61，CUDA 12.9，驱动 R580；nvcc C++20，利用已安装的旧版 Nsight Systems 所带的 NVTX3 头文件。
- 已在真实 P102 单卡通过 9 个完整机制的原生 CUDA small 和 large 实验（01–07、11、12），以及 2 个部分机制（08、09）。08 不具备硬件 cp.async，09 仅运行真实 cuBLAS SGEMM 和 bias/ReLU 基线路径，CUTLASS Sm80 fused epilogue 未执行。
- 推理 27 分页 KV、28 连续批处理和 36 KV 分层留存的纯 CPU 模型均已在家用机器实测通过，不依赖 PyTorch/GPU。
- 已验证课程专用 Conda 环境：Python 3.13.5、PyTorch 2.7.1+cu126、CUDA runtime 12.6。P102 SM61 的真实 CUDA 向量加法和 FP32 矩阵乘法通过。使用清华 Conda / 阿里 PyPI 国内镜像，关闭代理，克隆已有兼容环境、仅补齐缺失依赖；`pip check` 最终无缺失依赖。PyTorch 2.14.0+cu126 的先前下载超时，尚未验证该版本的 SM61 兼容性。
- 39 个单机 Python/CPU small 候选全部执行：初次 36 项通过；修复推理 26 的 FP32 元素字节计算、训练 24 所需的确定性 cuBLAS 工作区设置，两项重跑通过，共 **38/39**。GPU 基础 08 真实报告 `CUPTI_ERROR_CMP_DEVICE_NOT_SUPPORTED`，现明确标记不支持，不伪造 profiler 结果。
- 累计 **52 个独立实验通过**（44 个适配核心/CPU、8 个部分机制；其中 9 个原生 CUDA 同时完成 large）；15 个适配器纯 CPU 单元测试通过（含 GPU UUID 绑定）；真实 `nvidia-smi` 只读 UUID 选择与复查通过，本次安全修复未重新运行 CUDA 实验。所有结果是 P102 适配证据，不是 H100/H200 原始实验资格。
- 全部 110 个实验 ID 已纳入 catalog：50 个单机或 CPU 核心机制（9 native、35 Python、6 CPU），8 个部分机制（2 native、6 Python），12 个**仅在两张卡均空闲且 NCCL 兼容后**尝试的单机双卡机制，40 个暂无本地替代实现（含 GPU 基础 08）。70 个可尝试候选中 52 已实测通过，另 18 个待模型/框架依赖或双卡验证。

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

每次执行产生一个新的证据目录：`adapter.json`、`run.log`、实际编译或执行的 `labs/` 副本，以及 Python 实验 JSON。请勿将真实设备/结果目录提交 Git。运行器将 `--gpus` 指定的 nvidia-smi 显示索引解析为完整 GPU UUID，检查每张目标卡是 P102-100 且至少 90% 显存空闲；在编译后按相同 UUID 再次检查，按选择顺序传给 `CUDA_VISIBLE_DEVICES`，拒绝不明确、忙碌或消失的设备。NVML 显示索引不保证等于 CUDA ordinal；证据目录中的 UUID 仅供本地核验，不应提交。显存检查是快照而非排他预约，仍须明确目标设备空闲。默认 small；large 必须确认内存和运行时间后主动选择。

## Python 部分（已验证 Conda 配置）

保留系统 CUDA 12.9 和原 Conda 环境；优先复制已验证兼容的 PyTorch CUDA12.6 环境。以下 `cu12` 是已有兼容环境的示例名称，`PREFIX` 是独立课程环境。先检查源环境，不使用代理，不改全局配置。

```bash
unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
export NO_PROXY='*' no_proxy='*'
PREFIX="$HOME/nebius-p102-conda"
# 有本地缓存时先用 --offline；缓存缺失时，仅从可信国内镜像补齐。
conda create -y --offline --clone cu12 --prefix "$PREFIX"
# 在课程环境配置国内源，不改原环境或用户全局配置
cat > "$PREFIX/.condarc" <<'EOF'
channels:
  - https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud/conda-forge
  - https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
channel_priority: strict
show_channel_urls: true
proxy_servers: {}
EOF
cat > "$PREFIX/pip.conf" <<'EOF'
[global]
index-url = https://mirrors.aliyun.com/pypi/simple/
timeout = 60
retries = 3
EOF
export CONDARC="$PREFIX/.condarc" PIP_CONFIG_FILE="$PREFIX/pip.conf"
"$PREFIX/bin/python" -m pip check
# 运行器会在指定物理设备上执行真实 CUDA smoke 并校验 UUID/空闲显存。
python3 courses/p102/run.py run gpu-fundamentals 01 --gpus 1 \
  --python "$PREFIX/bin/python"
```

确认 wheel 版本为 `2.7.1+cu126`，真实运行 Pascal 算子后才开始实验。若克隆提示缺少 CUDA 元包，先按已安装版本约束 dry-run；本次仅补齐 `cuda-toolkit[cublas]==12.6.3`（现有 cuBLAS 12.6.4.1 满足依赖），未升级任何 CUDA 库。不要让 pip 自动升级 PyTorch 到 CUDA 13；`2.14.0+cu126` 仅是此前候选、未实测。
- 推理/训练的 HF、LoRA、GRPO 实验需按原课程 requirements 的具体版本另配 Transformers、PEFT、TRL、datasets、accelerate，保留已验证的 torch 2.7.1+cu126 固定版本；安装后逐项确认 ABI 与模型 revision。适配版 FP32 不等于 BF16 路径。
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
