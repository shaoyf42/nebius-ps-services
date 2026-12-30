#!/usr/bin/env python3
"""Validate Chinese site path/anchor closure, inventory and complete source text."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re,subprocess
from urllib.parse import unquote,urlsplit
from course_builder.config import ROOT,COURSES

class Page(HTMLParser):
    def __init__(self,path):
        super().__init__(convert_charrefs=True)
        self.path=path;self.ids=Counter();self.links=[];self.lessons=0
        self.sources=[];self.src=None;self.data=[]
        self.literal_markup=[];self.non_prose_depth=0
        self.tags=[];self.english_prose=[];self.english_descriptions=[]
        self.feed(path.read_text(encoding="utf-8"))
    def handle_starttag(self,tag,attrs):
        if tag not in {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}:self.tags.append(tag)
        if tag in ("code","pre","script","style"):self.non_prose_depth+=1
        a=dict(attrs)
        if a.get("id"):self.ids[a["id"]]+=1
        if tag=="a" and "href" in a:self.links.append(a["href"])
        if "data-lesson-number" in a:self.lessons+=1
        if tag=="code" and "data-source" in a:self.src=a["data-source"];self.data=[]
    def handle_data(self,d):
        if self.src is not None:self.data.append(d)
        if not self.non_prose_depth and ("**" in d or re.search(r"&(?:#(?:x[0-9a-fA-F]+|[0-9]+)|[a-zA-Z]+);",d)):
            self.literal_markup.append(d.strip()[:160])
        # References may retain original publication titles, and formulas use
        # mathematical notation. Learner-facing prose and figure descriptions
        # must not silently fall back to full English paragraphs.
        value=" ".join(d.split())
        if value and not re.search(r"[\u3400-\u9fff]",value):
            words=re.findall(r"[A-Za-z]+(?:[-'][A-Za-z]+)*",value)
            math_only=(len(words)<12 and re.search(r"[×=₀-₉]",value) and not re.search(r"[.!?]$",value))
            if not self.non_prose_depth and len(words)>=6:
                if self.tags and self.tags[-1]=="desc":
                    self.english_descriptions.append(value[:160])
                elif "a" not in self.tags and "svg" not in self.tags and not math_only:
                    self.english_prose.append(value[:160])
    def handle_endtag(self,tag):
        if tag in self.tags:self.tags=self.tags[:len(self.tags)-1-self.tags[::-1].index(tag)]
        if tag in ("code","pre","script","style"):self.non_prose_depth-=1
        if tag=="code" and self.src is not None:
            self.sources.append((self.src,"".join(self.data)));self.src=None

def main():
    repo=ROOT.parent
    paths=[ROOT/"index.html",ROOT/"lab-guide.html"]+[ROOT/n/"index.html" for n in COURSES]
    pages={p:Page(p) for p in paths}
    files=set(subprocess.check_output(["git","-C",str(repo),"ls-files"],text=True).splitlines())
    issues=[];links=0;labs=0;lessons=0
    for p,page in pages.items():
        lessons+=page.lessons
        for literal in page.literal_markup:issues.append(f"unrendered prose markup: {p}: {literal}")
        for literal in page.english_prose:issues.append(f"unlocalized learner prose: {p}: {literal}")
        for literal in page.english_descriptions:issues.append(f"unlocalized SVG description: {p}: {literal}")
        for k,n in page.ids.items():
            if n!=1:issues.append(f"duplicate id: {p} #{k}")
        for link in page.links:
            u=urlsplit(link)
            if u.scheme or link.startswith("//"):continue
            links+=1
            target=(p.parent/unquote(u.path)).resolve() if u.path else p
            if not target.is_relative_to(repo) or (not target.is_file() and target.relative_to(repo).as_posix() not in files):
                issues.append(f"missing path: {p} {link}");continue
            if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:
                issues.append(f"missing anchor: {p} {link}")
        for source,actual in page.sources:
            f=p.parent/source
            if actual!=f.read_text(encoding="utf-8"):issues.append(f"code mismatch: {f}")
            if re.match(r"labs/\d+_",source):labs+=1
    if (lessons,labs)!=(105,110):issues.append(f"unexpected inventory: {lessons} lessons, {labs} labs")
    if issues:raise SystemExit("\n".join(issues))
    print(f"Verified {len(pages)} pages, {links} local links, {lessons} lessons, {labs} identical numbered lab source listings; no duplicate IDs, unresolved links, or untranslated prose passages.")
if __name__=="__main__":main()
