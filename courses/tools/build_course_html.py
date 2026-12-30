#!/usr/bin/env python3
"""Build/check Simplified Chinese static course pages from canonical sources."""
import argparse
from pathlib import Path
from course_builder.zh_pages import Build

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="verify generated HTML without modifying files")
    parser.add_argument("--no-summary",action="store_true",help=argparse.SUPPRESS)
    parser.add_argument("courses",nargs="*",help="accepted for upstream CLI compatibility; the complete site is rebuilt")
    args=parser.parse_args()
    pages=Build().make()
    for p,data in pages.items():
        data=data.encode("utf-8")
        if args.check:
            if not p.exists() or p.read_bytes()!=data:raise SystemExit(f"Stale HTML: {p}")
        else:
            tmp=p.with_name(p.name+".tmp");tmp.write_bytes(data);tmp.replace(p)
        print("current" if args.check else "built",p.relative_to(Path(__file__).resolve().parents[1]))
if __name__=="__main__":main()
