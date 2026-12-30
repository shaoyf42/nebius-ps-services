# 中文课程网站的构建与维护

本分支为 Nebius 课程的非官方简体中文译本。原英文仓库的课程路径不变；本分支在这些路径直接维护中文 Markdown，英文正文可从 `main` 或上游仓库阅读。HTML 是从 Markdown 生成的发布产物，不应手工编辑。代码、实验依赖、原英语 SVG 图内文字、原始 Grafana 数据和实验结果压缩包未改动；译本未重跑 GPU 实验，也未验证 CANN 迁移。

中文生成器复用原课程站的 CSS、课程卡片和阅读导航布局、被动 SVG 校验、概览图几何布局、代码注释着色及原实验清单。它把原版 English-only 文本字段解析和元数据校验替换为适合中文的 Markdown 渲染；编号、源锚点、实验文件名和机器可读清单保持稳定。图示及实验源码与指南仍嵌入课程页面，浏览器不需要 JavaScript 或在线依赖。

## 编辑与构建

在仓库根目录执行：

```bash
python3 -m venv .venv-zh
source .venv-zh/bin/activate
python -m pip install -r courses/tools/requirements-zh.txt
./courses/build-courses.sh
```

该命令重建 11 个静态 HTML 页面，再验证生成结果、课程/实验准备清单、内部链接与嵌入的源码。也可只检查：
```bash
python -B courses/tools/build_course_html.py --check
python -B courses/tools/validate_zh_site.py
```

原英文维护工具及实验数据生成逻辑保留在仓库中，英文特定的教材格式验证应在 main 运行。中文页面构建不会重生成实验结果 ZIP，避免改变原发布证据；若更新真实实验结果，应遵循原仓库的证据导出流程。

## 目录与部署

- `courses/index.html`：中文课程总目录和学习路线。
- `courses/lab-guide.html`：共享实验指南。
- `courses/<course>/COURSE.md`：唯一正文；`index.html` 是生成的阅读页面。
- `courses/<course>/reference/labs/*.md`：实验说明；`labs/*` 是原始可执行源码。
- `courses/<course>/LABS.md`：实验索引；课程网页嵌入完整实验说明、源码及下载链接。
- `main`：英文原文；本分支早期双目录译本可在提交 2e57d91 中访问。

GitHub Pages 可配置从 `zh-CN` 分支的仓库根目录发布（保持原仓库 `.nojekyll`），打开 `/courses/` 即为中文课程。修改 Markdown 后重建 HTML，再提交正文和生成结果。

原源文件固定于 5adb8b405d02ff76437a75143ab371f2dcf06c8f，Apache License 2.0；第三方资料和源代码沿用原许可。
