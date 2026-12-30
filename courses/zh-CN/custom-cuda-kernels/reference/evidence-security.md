> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/custom-cuda-kernels/reference/evidence-security.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="evidence-security"></a>

# 证据安全

将原始构建日志、原始性能分析器报告、调度器输出、设备清单和运行时制品保密。公开摘要可以包含官方组件版本、H100 系列、计算能力、形状、指标、正确性和限定范围的决策。在发布前删除用户名、绝对路径、主机名、调度器标识符、私有镜像仓库、端点、凭据以及客户或模型数据。

<a name="shared-viewer-copies"></a>

## 共享查看器副本

性能分析阶段成功后会自动将其原生报告的经验证副本交付到已安装的 Nsight 查看器目录。现有共享查看器的受众可以读取这些副本；查看器不提供按用户划分的报告隔离。仅提交报告内容已获准向该受众共享的工作负载。私有原件、日志与其他结果仍保存在作业目录中。检查 `viewer_delivery`，使用作业打印的确切查看器路径；`sbatch` 之后无需手动复制或改变权限。

