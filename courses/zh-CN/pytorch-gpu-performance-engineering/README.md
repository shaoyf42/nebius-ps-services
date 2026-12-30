> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/pytorch-gpu-performance-engineering/README.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="pytorch-for-gpu-performance-engineering"></a>

# 面向 GPU 性能工程的 PyTorch

[阅读课程](COURSE.md) · 预计引导学习时间：3 小时

面向能够阅读基本 Python 的工程师提供可视化基础课程。16 课说明张量形状与运算、数值格式、模型执行、内存、传输、批处理、GPU 计时以及编译。带注释的小型示例与示意图将各项运算同其输入、输出与开销联系起来。

不要求实验、实践或环境设置。可以在任何计算机上阅读 CUDA 示例；阅读示例不能验证 GPU 性能或运行时支持。

在 [GPU 性能工具](../gpu-performance-tools/COURSE.md) 之后、[GPU 基础](../gpu-fundamentals/COURSE.md) 之前阅读，然后继续学习 [GPU 性能优化](../gpu-optimizations/COURSE.md)。准备实践课程时使用[实验指南](../lab-guide.md)。

<a name="maintainer-notes"></a>

## 维护者说明

规范教学内容位于 `COURSE.md`；课程身份与阅读时长位于 `reference/course.json` 和 `SYLLABUS.md`。原创示意图注册于 `reference/visual-manifest.json`，并显式放置在所属讲解中。课程没有执行环境或运行时软件包。使用 `####` 表示课程字段内的子章节；渲染器将其保留为字段 `h3` 标题下的 `h4`，包括含示意图的字段。
对于双面板比较，使用分别占一行的 `<!-- comparison:start -->`、`<!-- comparison:next -->` 和 `<!-- comparison:end -->` 包围普通 Markdown。每个非空面板可以包含其标题、讲解、注册示意图及围栏代码。不允许嵌套；宽屏展示并列栏，窄屏保留阅读顺序。

从课程根目录运行 `./build-courses.sh` 重新构建共享目录、指南与课程发布文件。`python3 -B tools/validate_text_course.py` 检查所有阅读配置；`python3 -B tools/build_course_html.py --check` 在不写入的情况下检查是否最新。证据及局限参见 `PUBLICATION-REVIEW.md`。

