"""Chinese presentation of the existing Nebius catalog, using its CSS."""
import html
from .config import ROOT, COURSES
from .shell import license_footer

def esc(x):return html.escape(str(x), quote=True)

GROUPS=[
    ("入门","认识集群，然后为实践做好准备","foundations",("soperator","lab-guide")),
    ("GPU 基础","建议依次学习","foundations",("gpu-performance-tools","pytorch-gpu-performance-engineering","gpu-fundamentals","gpu-optimizations")),
    ("专项课程","选择学习方向","specializations",("llm-training","llm-inference","custom-cuda-kernels")),
    ("高级通信实验","两台各 8 张 H100，具备 InfiniBand","",("advanced-gpu-communication",)),
]
COPY={
 "soperator":("认识作业背后的集群","通过文字和例题学习 Slurm 与 Soperator，理解从资源申请、调度到执行和排查的全过程。",["说明 Slurm 与 Kubernetes 的分工","理解批处理和交互式作业命令","解读资源、状态和日志"],["Slurm","Kubernetes","阅读课 · 无实验"],"从这里开始；具备基本 Linux 知识，无需集群"),
 "lab-guide":("一次准备，随后运行实验","准备共享实验环境，运行课程实验，在 Grafana 与 NVIDIA Nsight 中查看分析数据。",["准备集群和课程运行环境","提交实验并查找结果","浏览仪表板和性能报告"],["共享配置","实验执行","结果"],"运行实验前使用；阅读课程不需要配置环境"),
 "gpu-performance-tools":("理解性能证据","原生 Slurm 作业、NVIDIA Nsight、PyTorch profiler 和 Grafana 指标的简明参考。",["阅读性能工具命令及参数","区分时间线、计数器和算子汇总","追踪从采集到仪表板的指标"],["Nsight","PyTorch","参考课 · 无实验"],"GPU 基础和实践之前阅读，无需集群"),
 "pytorch-gpu-performance-engineering":("读懂张量运算","用可视化和带注释的例子建立形状、运算、内存和 GPU 执行基础。",["追踪 shape、dtype 和 device","区分视图、复制和归约","识别传输与完成边界"],["PyTorch","图示例题","阅读课 · 无实验"],"基本 Python；GPU 基础之前学习，无需 GPU"),
 "gpu-fundamentals":("理解硬件如何运行程序","在开始优化前建立 GPU 执行的心智模型，把代码与运行它的硬件联系起来。",["解释线程、线程束与调度","推理内存和精度","阅读拓扑和健康状态证据"],["执行","内存","精度"],"实践前阅读性能工具和 PyTorch 性能工程"),
 "gpu-optimizations":("把测量变成决策","建立基线、寻找瓶颈、只改变一个变量并重新测量，形成可重复的性能优化流程。",["异步性能测量","依据 profiler 证据定位瓶颈","在等价工作量下评估改动"],["PyTorch","Profiling","数据搬运"],"前置：GPU 基础"),
 "llm-training":("理解模型如何学习","把学习目标与训练系统联系起来，探索正确性、内存、精度和分布式执行。",["保留预期训练目标","管理训练内存与精度","分析通信和恢复"],["梯度","分布式训练","恢复"],"前置：GPU 基础与性能优化"),
 "llm-inference":("追踪从提示词到 token 的请求","理解语言模型生成，并探索服务容量、延迟、吞吐量和质量之间的取舍。",["解释 Prefill、Decode 与 KV Cache","测量延迟与吞吐量","评估组批和服务行为"],["模型服务","KV Cache","延迟"],"前置：GPU 基础与性能优化"),
 "custom-cuda-kernels":("让硬件成为编程模型","判断何时值得编写自定义内核，并以正确性和性能基线来构建、验证和分析 CUDA C++ 内核。",["将计算映射到 GPU 执行","构建并验证 CUDA 内核","和高效库基线比较"],["CUDA C++","内核设计","验证"],"前置：GPU 基础与性能优化"),
 "advanced-gpu-communication":("追踪 GPU 间传输的字节","面向 16 张 H100 的实践集合：定位通信问题，优化训练吞吐量及分布式服务延迟。",["测量 NVLink 与 InfiniBand 路径","重叠训练通信","分析路由与 KV 传输"],["16 张 H100","InfiniBand","纯实验课"],"完整路线：基础、优化及训练/推理基础；GPU 基础第 12 课先实验 02 再实验 08。"),
}
def href(n):return "lab-guide.html" if n=="lab-guide" else n+"/index.html"
def footer():
    return license_footer().replace("Provided free of charge for learning and education.","免费用于学习与教育。中文为非官方译本。").replace("Licensed under","许可协议：").replace("Third-party materials retain their respective licenses.","第三方材料仍适用各自的许可。").replace("License and notices","许可与声明")
def render_catalog(titles,metadata):
    entries=[n for _,_,_,ns in GROUPS for n in ns]
    cards={};groups=[];path=[]
    for i,n in enumerate(entries,1):
        eyebrow,intro,outcomes,tags,pre=COPY[n]
        hours="共享指南" if n=="lab-guide" else f'{metadata[n]["estimated_guided_hours"]} 小时指导学习'
        cards[n]=f'<article class="course-card resource-{n}" id="{n}"><div class="card-top"><span class="course-number">{i:02d}</span><span class="course-hours">{esc(hours)}</span></div><p class="card-eyebrow">{esc(eyebrow)}</p><h3>{esc(titles[n])}</h3><p class="course-description">{esc(intro)}</p><ul class="course-outcomes">'+''.join(f'<li>{esc(x)}</li>' for x in outcomes)+'</ul><div class="course-tags" aria-label="主题">'+''.join(f'<span>{esc(x)}</span>' for x in tags)+f'</div><div class="card-bottom"><p class="prerequisite">{esc(pre)}</p><a class="course-link" href="{href(n)}" aria-label="阅读 {esc(titles[n])}">{"阅读指南" if n=="lab-guide" else "阅读课程"} <span aria-hidden="true">↗</span></a></div></article>'
    for gi,(label,desc,cls,names) in enumerate(GROUPS,1):
        path.append(f'<p class="path-group-label">{esc(label)} · {esc(desc)}</p><ol class="path-foundations path-group-{cls or "advanced"}" start="{entries.index(names[0])+1}">'+''.join(f'<li value="{entries.index(n)+1}"><span class="path-step" aria-hidden="true">{entries.index(n)+1:02d}</span><a href="#{n}">{esc(titles[n])}<small>{esc(COPY[n][0])}</small></a></li>' for n in names)+'</ol>')
        groups.append(f'<div class="collection-label"><span>{gi:02d} / {esc(label)}</span><p>{esc(desc)}</p></div><div class="course-grid {cls}">'+''.join(cards[n] for n in names)+'</div>')
    css=(ROOT/"tools/catalog.css").read_text()
    count=sum(len(m.get("labs",[])) for m in metadata.values())
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Nebius GPU 性能工程课程非官方中文译本：八门课程、高级通信实验和共享实验指南。"><title>GPU 性能工程课程 · 中文学习版</title><link rel="icon" href="data:,"><style>{css}</style></head><body><a class="skip-link" href="#main">跳到课程</a>
<div class="site-header"><a class="wordmark" href="index.html" aria-label="中文课程首页">nebius<span>中文课程</span></a><nav aria-label="主导航"><a href="#catalog">探索课程</a><a href="#learning-path">学习路线</a><a href="https://github.com/shaoyf42/nebius-ps-services/tree/zh-CN/courses">GitHub ↗</a><a href="https://nebius.github.io/nebius-ps-services/courses/">英文原站 ↗</a></nav></div>
<main id="main"><header class="hero"><div class="hero-copy"><p class="eyebrow"><span class="status-dot" aria-hidden="true"></span> 理解系统，读懂结果</p><h1>GPU 性能<br><span>工程课程</span></h1><p class="hero-description">从 Slurm 和 Soperator 开始，在 GPU 基础前学习性能工具和 PyTorch。遵循共享实验指南准备环境，学习 GPU 优化，再进入大语言模型训练、推理或自定义 CUDA 内核。最后通过高级通信实验理解多 GPU、多节点系统。</p><div class="hero-actions"><a class="button primary" href="soperator/index.html">开始第一课 ↗</a><a class="button secondary" href="lab-guide.html">准备与运行实验 →</a></div><p class="platform-note">GPU 性能 · Linux · Slurm · 非官方简体中文译本</p></div>
<aside class="learning-map" id="learning-path" aria-labelledby="path-title"><div class="map-heading"><p class="eyebrow">学习路线</p><span class="map-count">{len(entries)} 项学习资源</span></div><h2 id="path-title">打好基础。<br>再选择方向。</h2>{"".join(path)}<p class="path-note">三门专项课程相互独立。GPU 基础第 12 课进入<a href="#advanced-gpu-communication">高级通信实验</a>，按实验就绪检查要求执行。没有 GPU 也可以阅读课程和源码。</p></aside></header>
<div class="catalog-facts" aria-label="课程概览"><p><strong>{len(COURSES)-1}</strong> 门课程</p><p><strong>1</strong> 套高级实验</p><p><strong>1</strong> 份共享实验指南</p><p class="fact-note">{count} 个实践实验。<br>免费阅读。</p></div>
<section id="catalog" class="catalog-section" aria-labelledby="catalog-title"><div class="section-heading"><div><p class="eyebrow">课程集合</p><h2 id="catalog-title">理解原理。<br>付诸实践。</h2></div><p>从基础开始，围绕工作负载中的问题深入学习。</p></div>{"".join(groups)}</section>
<section class="approach" aria-labelledby="approach-title"><div><p class="eyebrow">从概念到证据</p><h2 id="approach-title">学习、实践、回顾</h2><p>理论课、阅读课程与实践实验相结合。高级课程通过完整实验培养通信分析能力。</p></div><ol><li><span>01</span><div><h3>掌握机制</h3><p>从定义、心智模型和图示开始。</p></div></li><li><span>02</span><div><h3>完成实验</h3><p>阅读前置条件、检查源码并运行实验。</p></div></li><li><span>03</span><div><h3>解释证据</h3><p>验证正确性，解释测量，决定下一步。</p></div></li></ol></section>
<p class="environment-note">所有课程均可浏览。实验需要满足原课程的 Linux/Slurm、H100 和依赖要求；此中文译本未重新执行 GPU 实验，未验证 CANN 迁移。原有代码、数据及图内英文保留。</p>{footer()}</main></body></html>'''
