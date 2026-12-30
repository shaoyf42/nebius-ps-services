> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/soperator/NEXT-STEPS.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="where-to-go-next"></a>

# 下一步去哪里

选择一个符合你后续工作需求的可选方向。

- **继续学习 GPU 课程**

  使用课程切换器，先阅读 GPU 性能工具，然后是 [GPU 性能工程中的 PyTorch](../pytorch-gpu-performance-engineering/COURSE.md)，再阅读 GPU 基础。工具参考课程介绍实验所用的性能分析器命令和证据。当你决定运行实践实验时，参考[实验准备](../lab-guide.md#lab-preparation)，查阅统一设置命令及完成摘要。使用相应课程的实验指南，了解准确的资源请求及性能调查步骤。本入门课程解释这些命令背后的调度器行为。

- **探索作业数组（job array）**

  对于更多相似且独立的作业，学习 Slurm 作业数组：一个数组将带索引的实例关联到一次提交，并用并发限制约束同时执行的数量。思考如何调整输入选择和输出命名，确保实例不会覆盖彼此。

- **协调有依赖关系的作业**

  对于流水线，可学习 Slurm 作业依赖关系：下游作业可以等待上游结果，而无需使用 shell 轮询循环。思考何时成功的进程退出就足够，何时还必须检查应用产物。

- **阅读管理员参考资料**

  对集群管理员而言，版本化的 Soperator API 和 Helm chart 源码解释了部署选项及调节过程。阅读资料不需要修改集群。将用户作业调查与工作节点、分区或账户管理变更分开。公开参考资料如下。

