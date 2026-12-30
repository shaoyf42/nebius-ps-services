> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/soperator/README.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="soperator-a-nebius-slurm-cluster-running-on-kubernetes"></a>

# Soperator：在 Kubernetes 上运行的 Nebius Slurm 集群

[阅读网页版课程](COURSE.md) 或 [Markdown 课程正文](COURSE.md)。

六课介绍 Slurm、Soperator 在 Kubernetes 上的组件，以及提交和调查作业的命令。示例及阅读检查解释资源申请以及登录、控制器和工作 Pod 的职责。

具备基础 Linux shell 知识即可。无需集群、实验或准备工作。HTML 包含所有教学内容，也可保存到本地离线阅读。

<a name="readiness-checkpoints"></a>

## 准备情况检查

继续学习前，解释为何已被受理的批处理作业可能仍未运行，为何仅申请资源不会使登录 shell 获得 GPU，以及为何单凭退出成功不能证明应用正确。这些检查有助于为 GPU 实践课程做好准备。

<a name="maintain-this-course"></a>

## 维护本课程

**面向课程维护者。** 修改 Markdown 和 `reference/course.json`，再从上一级 `courses` 目录运行：

```bash
python3 tools/build_course_html.py
python3 tools/validate_all_courses.py
python3 -m pytest tests/test_text_course.py tests/test_course_catalog.py tests/test_sync_labs.py -q
```

构建全部课程将刷新共享导航。纯文本配置拥有专用校验器，无需 GPU 运行时资源。确保命令示例适合公开，并区分文档记载的语法与实际验证。发布证据见 [PUBLICATION-REVIEW.md](../../soperator/PUBLICATION-REVIEW.md)。

