> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/llm-inference/reference/labs/16_model_artifact_audit.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="lab-16-audit-model-tokenizer-configuration-and-license-identity"></a>

# 实验 16：审计模型、分词器、配置及许可证身份

仅凭模型名称无法完整标识推理工作负载。权重、分词器、配置、生成设置及代码加载策略都可能影响行为。

<a name="diagram"></a>

## 示意图

![加载前验证每一项模型制品](../../../../llm-inference/reference/diagrams/verify-every-model-artifact-before-loading.svg)

<a name="run"></a>

## 运行

```bash
# Normal execution
sbatch slurm/16_model_artifact_audit.sbatch --workload small

# Optional profiling
sbatch slurm/16_model_artifact_audit.sbatch --workload small --profiler all
```

<a name="check-your-results"></a>

## 检查结果

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/16_model_artifact_audit/jobs/<JOB_ID>/result.json
```

制品身份是实验的一部分，而不是无关紧要的行政细节。

