"""Build the zh-CN course website from the canonical translated Markdown.

Upstream CSS, code comment highlighting, diagram layouts and passive-SVG policy
are reused. Stable source anchors and lab IDs are not localized. There is no
English duplicate of the course prose in this renderer.
"""
from __future__ import annotations
from pathlib import Path
import base64, html, json, mimetypes, posixpath, re, subprocess, unicodedata
from urllib.parse import unquote, urlsplit
from markdown_it import MarkdownIt
from .config import ROOT, COURSES
from .code import render_code, source_language
from .metadata import OverviewDiagram
from . import visuals
from .markdown import slug
from .zh_catalog import render_catalog,footer,href

repo=ROOT.parent
esc=lambda s:html.escape(str(s),quote=True)
A=re.compile(r'<a name="([^"]+)"></a>')
TITLE=re.compile(r'^# (.+)$', re.M)
LAYOUT={"流程":"flow","比较":"comparison","层次":"hierarchy","Roofline":"roofline","拓扑":"topology","时间线":"timeline","重叠":"overlap","循环":"cycle","矩阵":"matrix","决策":"decision","流水线":"pipeline"}
FIELDS={"目标":"lesson-outcome","工作原理":"how-it-works","实践":"practice","心智模型":"mental-model","核心认知":"mental-model","参考资料":"references","参考文献":"references"}
SUPPORT_ORDER=["README.md","MISSION.md","SYLLABUS.md","VERSIONS.md","LABS.md","reference/cluster-smoke-test.md","reference/lab-mechanisms.md","reference/benchmark-record.md","reference/evidence-security.md","reference/tooling-setup.md","reference/visual-plan.md","NEXT-STEPS.md","GLOSSARY.md","RESOURCES.md"]

def title(p):
    m=TITLE.search(p.read_text())
    if not m:raise ValueError(f"No title: {p}")
    return m.group(1)

def text(p):return p.read_text(encoding="utf-8")
def pos(p):return p.relative_to(repo).as_posix()
def strip_title(source):
    return TITLE.sub("",source,count=1)
def support_title(source):
    return TITLE.sub(lambda m:"### "+m.group(1),source,count=1)
def course_path(n):return ROOT/n/"index.html"
def lab_anchor(p):return "lab-"+slug(p.stem)
def doc_anchor(p):
    if p==ROOT/"README.md":return "main"
    if p.name=="COURSE.md":return "course-overview"
    if p.parent.name=="labs":return lab_anchor(p)
    if p.name=="NEXT-STEPS.md":return "next-steps"
    if p.name=="GLOSSARY.md":return "guide-glossary"
    if p.name=="RESOURCES.md":return "official-references"
    return "guide-"+slug(p.relative_to(ROOT/p.relative_to(ROOT).parts[0]).as_posix().removesuffix(".md"))
def prefix(p):return "" if p==ROOT/"README.md" or p.name=="COURSE.md" else doc_anchor(p)+"-"
def dest_page(p):return ROOT/"lab-guide.html" if p==ROOT/"README.md" else course_path(p.relative_to(ROOT).parts[0])

def chinese_svg_label(value,x,y,*,anchor="middle",width=18,max_lines=3):
    # Wrap by approximate visual width, treating CJK as two Latin characters.
    # If a localized caption exceeds the original slot, shrink the type only as
    # needed rather than discard content. The original diagrams retain geometry.
    effective=width; lines=[]; line=""; units=0
    for word in re.findall(r'[\u3400-\u9fff]|[^\s\u3400-\u9fff]+|\s+',value):
        n=sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in word)
        if line and units+n>effective:
            lines.append(line.rstrip());line="";units=0
        if word.isspace() and not line:continue
        line+=word;units+=n
    if line:lines.append(line.rstrip())
    lines=lines or [""]
    size=min(18,18*max_lines/max(len(lines),max_lines),18*width/max(width,max(sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in l) for l in lines)))
    dy=size*1.2;base=y+size/3-(len(lines)-1)*dy/2
    spans="".join(f'<tspan x="{x}" dy="{0 if i==0 else dy:.2f}">{esc(s)}</tspan>' for i,s in enumerate(lines))
    return f'<text x="{x}" y="{base:g}" text-anchor="{anchor}" font-size="{size:g}">{spans}</text>'

class Build:
    def __init__(self):
        self.metadata={n:json.loads(text(ROOT/n/"reference/course.json")) for n in COURSES}
        self.titles={n:title(ROOT/n/"COURSE.md") for n in COURSES}|{"lab-guide":"共享实验指南"}
        self.docs={ROOT/"README.md"}
        for n in COURSES:
            self.docs.update(p for p in (ROOT/n).rglob("*.md") if p.name=="LABS.md" or text(p).startswith("> 中文译本（非官方）"))
        self.refs=set(subprocess.check_output(["git","-C",str(repo),"ls-files"],text=True).splitlines())
        self.refs.update(pos(p) for p in self.docs)
        self.pages={ROOT/"index.html", ROOT/"lab-guide.html",*(course_path(n) for n in COURSES)}
        self.overviews={}
        self.rendered=set();self.fig_count=0;self.lab_count=0;self.lesson_count=0;self.code_fallback=[]
        self.md=MarkdownIt("commonmark",{"html":True,"linkify":False,"typographer":False}).enable("table")
        self.md.renderer.rules["link_open"]=self.link_open
        self.md.renderer.rules["image"]=self.image
        self.md.renderer.rules["fence"]=self.fence
        self.md.renderer.rules["table_open"]=lambda tokens,idx,options,env:'<div class="table-scroll"><table>\n'
        self.md.renderer.rules["table_close"]=lambda tokens,idx,options,env:'</table></div>\n'
        self.css=text(ROOT/"tools/course.css")
        self.build_overviews()

    def build_overviews(self):
        visuals.svg_label=chinese_svg_label
        for n in COURSES:
            p=ROOT/n/"reference/visual-plan.md"
            if not p.is_file():continue
            rows=[]
            for line in text(p).splitlines():
                if not line.startswith("|"):continue
                cells=[s.strip() for s in line.strip("|").split("|")]
                if len(cells)!=9 or not cells[5].isdigit():continue
                layer=LAYOUT.get(cells[7],cells[7])
                rows.append(OverviewDiagram(*cells[:5],int(cells[5]),"How it works",layer,"lesson"))
            markers={int(m.group(1)):m.group(0)[1:] for m in re.finditer(r"#diagram-(\d+)-[a-z0-9-]+",text(ROOT/n/"COURSE.md"))}
            if len(rows)!=len(markers):raise ValueError(f"{n}: visual plan {len(rows)} != markers {len(markers)}")
            for k,row in enumerate(rows,1):
                # diagram() produces the same layouts as the upstream builder.
                rendered=visuals.diagram(row,k,chinese=True)
                generated=f"diagram-{k}-{slug(row.title)}"
                stable=markers[k]
                rendered=rendered.replace(generated,stable)
                self.overviews[n,stable]=rendered

    def target(self,p,url):
        if not url:return ""
        value=urlsplit(url)
        if value.scheme or url.startswith("//"):return url
        path,fragment=value.path,value.fragment
        if not path:
            return "#"+prefix(p)+fragment if fragment else "#"+doc_anchor(p)
        target=(p.parent/unquote(path)).resolve()
        if target in self.docs:
            page=dest_page(target); frag=prefix(target)+fragment if fragment else doc_anchor(target)
            return self.page_link(dest_page(p),page,frag)
        if target in self.pages:
            return self.page_link(dest_page(p),target,fragment)
        if not target.is_relative_to(repo):raise ValueError(f"path escapes repository: {p}: {url}")
        rel=pos(target)
        if rel in self.refs or target.is_file():
            # Maintainer docs not part of translated corpus link to repository.
            if target.suffix==".md":
                return "https://github.com/shaoyf42/nebius-ps-services/blob/zh-CN/"+rel+("#"+fragment if fragment else "")
            return self.page_link(dest_page(p),target,fragment)
        if any(x.startswith(rel.rstrip("/")+"/") for x in self.refs):
            return "https://github.com/shaoyf42/nebius-ps-services/tree/zh-CN/"+rel+("#"+fragment if fragment else "")
        raise ValueError(f"unresolved source destination {pos(p)}: {url} → {rel}")

    @staticmethod
    def page_link(src,target,frag=""):
        path="" if src==target else posixpath.relpath(target,src.parent)
        return path+("#"+frag if frag else "") or "#main"
    def link_open(self,tokens,idx,options,env):
        t=tokens[idx];url=self.target(env["source"],t.attrGet("href") or "")
        attr=f'href="{esc(url)}"'
        if not url.startswith("#"):attr+=' target="_blank" rel="noopener noreferrer"'
        return "<a "+attr+">"
    def fence(self,tokens,idx,options,env):
        t=tokens[idx];lang=t.info.strip().split()[0] if t.info.strip() else ""
        try:inner=render_code(t.content,lang,source=pos(env["source"]))
        except ValueError:inner=esc(t.content);self.code_fallback.append((pos(env["source"]),lang))
        return f'<pre tabindex="0"><code class="language-{esc(lang)}">{inner}</code></pre>\n'
    def image(self,tokens,idx,options,env):
        t=tokens[idx]; p=env["source"]; url=t.attrGet("src") or ""; caption=t.content
        if url.startswith("#diagram-"):
            n=p.relative_to(ROOT).parts[0]; key=(n,url[1:])
            self.fig_count+=1;return self.overviews[key]
        target=(p.parent/unquote(urlsplit(url).path)).resolve()
        if not target.is_relative_to(repo) or not target.is_file():raise ValueError(f"image missing: {p}: {url}")
        self.fig_count+=1
        if target.suffix==".svg":
            fid="detail-"+slug(target.stem)
            # A registered SVG is validated by upstream. Prefix embedded resource IDs.
            svg,desc=visuals.passive_svg(ROOT,target)
            return f'<figure class="detail-diagram" id="{fid}" data-diagram-source="{esc(pos(target))}">{svg}<figcaption><strong>{esc(caption)}</strong><p>{esc(desc)}</p></figcaption></figure>'
        data=base64.b64encode(target.read_bytes()).decode()
        mime=mimetypes.guess_type(target)[0] or "application/octet-stream"
        return f'<figure class="guide-image"><img src="data:{mime};base64,{data}" alt="{esc(caption)}"><figcaption>{esc(caption)}</figcaption></figure>'
    def render(self,p,source=None):
        source=text(p) if source is None else source
        # Preserve stable, original source anchor names; prefix supporting docs
        # and labs to prevent duplicate ids when embedded in a course page.
        source=A.sub(lambda m:f'<span id="{prefix(p)+m.group(1)}"></span>',source)
        rendered=self.md.render(source,{"source":p})
        # Standalone Markdown images can arrive wrapped in <p>; figures are
        # block-level and must not be nested in a paragraph.
        rendered=re.sub(r'<p>\s*(<figure\b.*?</figure>)\s*</p>',r'\1',rendered,flags=re.S)
        return rendered
    def navigation(self,n):
        prefix_path="" if n=="lab-guide" else "../"
        entries=[]
        for k in ("soperator","lab-guide",*COURSES[1:]):
            if k==n:entries.append(f'<li><span aria-current="page">{esc(self.titles[k])}<span class="current-label">当前页面</span></span></li>')
            else:entries.append(f'<li><a href="{prefix_path+href(k)}">{esc(self.titles[k])}</a></li>')
        return f'<div class="catalog-navigation"><a class="catalog-home" href="{prefix_path}index.html">← 课程目录</a><details class="course-switcher"><summary>全部课程和指南</summary><ul>{"".join(entries)}</ul></details></div>'
    def shell(self,n,body,toc,hours=None,profile=""):
        name=self.titles[n];time=f'<p class="guided-hours">预计指导学习时间：{hours} 小时</p>' if hours else ""
        return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(name)} · 中文学习版</title><link rel="icon" href="data:,"><style>{self.css}</style></head><body class="{esc(profile)}"><a class="skip-link" href="#main">跳到课程</a><header><h1>{esc(name)}</h1>{time}<p class="guided-hours">Nebius 非官方简体中文译本 · <a href="https://nebius.github.io/nebius-ps-services/courses/">英文原站</a></p></header><div class="course-layout"><aside><nav id="course-contents" aria-label="课程目录">{self.navigation(n)}<details open><summary>目录</summary>{toc}</details></nav></aside><main id="main">{body}{footer()}</main></div></body></html>'''
    def sections(self,p):
        # Split on numbered H2 markers, not fenced code. The explicit source
        # anchor preceding each heading is kept as the stable lesson identifier.
        lines=text(p).splitlines(keepends=True);heads=[];fenced=False
        for i,line in enumerate(lines):
            if re.match(r'^\s*```',line):fenced=not fenced;continue
            if fenced:continue
            if re.match(r'^## \d+\.',line):
                j=i-1
                while j>=0 and not lines[j].strip():j-=1
                a=A.fullmatch(lines[j].strip()) if j>=0 else None
                ident=a.group(1) if a else slug(line[3:])
                heads.append((i, j if a else i,ident,line[3:].strip()))
        intro="".join(lines[:heads[0][1]]) if heads else "".join(lines)
        parts=[]
        for k,(i,j,a,h) in enumerate(heads):
            end=heads[k+1][1] if k+1<len(heads) else len(lines)
            parts.append((a,h,"".join(lines[i+1:end])))
        return intro,parts
    def lesson(self,p,anchor,heading,source,number):
        lines=source.splitlines(keepends=True);indices=[];fenced=False
        for i,line in enumerate(lines):
            if re.match(r'^\s*```',line):fenced=not fenced;continue
            if fenced:continue
            m=re.fullmatch(r'\*\*([^*]+)\*\*\s*',line.strip())
            if m and m.group(1) in FIELDS: indices.append((i,m.group(1)))
        if indices:
            b=self.render(p,"".join(lines[:indices[0][0]]))
            for k,(i,f) in enumerate(indices):
                end=indices[k+1][0] if k+1<len(indices) else len(lines)
                b+=f'<div class="{FIELDS[f]}"><h3>{esc(f)}</h3>{self.render(p,"".join(lines[i+1:end]))}</div>'
        else:b=self.render(p,source)
        self.lesson_count+=1
        legacy=re.sub(r"^\d+-","",anchor)
        alias=f'<span id="{esc(legacy)}"></span>' if legacy!=anchor else ""
        return f'<section class="lesson" id="{esc(anchor)}" data-lesson-number="{number}">{alias}<h2>{esc(heading)}</h2>{b}</section>'
    def source_listing(self,p,relative):
        raw=text(p);highlighted=render_code(raw,source_language(relative),source=pos(p))
        return f'<details class="lab-source" data-source="{esc(relative)}"><summary>完整源码：{esc(relative)}</summary><pre tabindex="0"><code data-source="{esc(relative)}">{highlighted}</code></pre></details>'
    def course(self,n):
        directory=ROOT/n;p=directory/"COURSE.md";md=self.metadata[n];self.rendered.add(p)
        intro,lessons=self.sections(p)
        body=f'<section id="course-overview"><h2>课程概览</h2>{self.render(p,strip_title(intro))}</section>'
        body+='<section id="course-contract"><h2>如何使用本课程</h2><div class="course-contract"><div><h3>学习</h3><p>先理解目标、机制和例题，再回顾心智模型。</p></div><div><h3>实践</h3><p><a href="../lab-guide.html#lab-preparation">准备实验环境</a>，明确条件和要比较的变量；验证正确性后再测量性能。</p></div><div><h3>回顾</h3><p>结合实测、基准记录、术语表和性能证据解释结论。</p></div></div></section>'
        toc='<ul class="section-links"><li><a href="#course-overview">课程概览</a></li><li><a href="#course-contract">如何使用本课程</a></li></ul>'
        if lessons:
            toc+='<h2>课次</h2><ol>'+''.join(f'<li><a href="#{esc(a)}">{esc(h)}</a></li>' for a,h,_ in lessons)+'</ol>'
            for i,(a,h,b) in enumerate(lessons,1):body+=self.lesson(p,a,h,b,i)
        entries=md.get("labs",[])
        if entries:
            toc+='<h2>实践与参考</h2><ul class="section-links"><li><a href="#labs">实践实验</a><details><summary>浏览实验</summary><ul>'
            body+='<section id="labs"><h2>实践实验</h2><p><strong>下载全部实验结果：</strong><br><a download href="reference/'+n+'-lab-results.zip">Grafana 仪表板与 Small、Large 结果</a></p><p><strong>设置环境：</strong><br><a href="../lab-guide.html#lab-preparation">实验环境准备指南</a></p>'
            for row in entries:
                relative=row["path"];source=directory/relative;lab=directory/"reference/labs"/(source.stem+".md")
                if lab not in self.docs:raise ValueError(f"missing translated lab {lab}")
                self.lab_count+=1;self.rendered.add(lab);a=lab_anchor(lab)
                toc+=f'<li><a href="#{a}">{esc(title(lab))}</a></li>'
                labtext=text(lab)
                # Keep the full translated guide, and expose identical complete
                # executable source as a disclosure just like the upstream site.
                body+=f'<article class="lab" id="{a}" data-lab-guide="complete"><h3>{esc(title(lab))}</h3>{self.source_listing(source,relative)}<div class="lab-guide">{self.render(lab,strip_title(labtext))}</div></article>'
            helpers=[x for x in sorted((directory/"labs").glob("*.py")) if not re.match(r"^\d+_",x.name)]
            body+='</section>'
            if helpers:
                body+='<section id="runtime-sources"><h2>完整运行时支持源码</h2>'+''.join(self.source_listing(x,x.relative_to(directory).as_posix()) for x in helpers)+'</section>'
            toc+='</ul></details></li><li><a href="#runtime-sources">运行时支持源码</a></li></ul>' if helpers else '</ul></details></li></ul>'
        supports=[x for x in self.docs if x.is_relative_to(directory) and x!=p and x.parent.name!="labs"]
        supports.sort(key=lambda x:(SUPPORT_ORDER.index(x.relative_to(directory).as_posix()) if x.relative_to(directory).as_posix() in SUPPORT_ORDER else 999,str(x)))
        if supports:
            toc+='<h2>课程指南与参考</h2><ul class="section-links">'+''.join(f'<li><a href="#{doc_anchor(x)}">{esc(title(x))}</a></li>' for x in supports)+'</ul>'
            body+='<section id="supporting-guides"><h2>课程指南与参考</h2>'
            for x in supports:
                self.rendered.add(x)
                body+=f'<article class="supporting-guide" id="{doc_anchor(x)}" data-document="{esc(x.relative_to(directory))}">{self.render(x,support_title(text(x)))}</article>'
            body+='</section>'
        return self.shell(n,body,toc,md.get("estimated_guided_hours"),"text-course" if not entries else "")
    def guide(self):
        p=ROOT/"README.md";self.rendered.add(p)
        toc='<ul>'+''.join(f'<li><a href="#{esc(m.group(1))}">{esc(m.group(2))}</a></li>' for m in re.finditer(r'<a name="([^"]+)"></a>\s*\n## (.+)',text(p)))+'</ul>'
        return self.shell("lab-guide",f'<section id="guide-content">{self.render(p,strip_title(text(p)))}</section>',toc,profile="text-course")
    def make(self):
        result={ROOT/"index.html":render_catalog(self.titles,self.metadata),ROOT/"lab-guide.html":self.guide()}
        for n in COURSES:result[course_path(n)]=self.course(n)
        if self.rendered!=self.docs:raise ValueError("missing or extra docs: "+str(self.docs^self.rendered))
        if self.lesson_count!=105 or self.lab_count!=110:
            raise ValueError(f"course inventory changed: {self.lesson_count} lessons, {self.lab_count} labs; review catalog before updating expected counts")
        print(f"Rendered {len(result)} pages, {len(self.docs)} Markdown source documents, {self.lesson_count} lessons, {self.lab_count} labs, {self.fig_count} image occurrences; code-coloring fallback {len(self.code_fallback)}")
        if self.code_fallback:print("Escaped unhighlighted code:",self.code_fallback)
        return result
