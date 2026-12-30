#!/usr/bin/env bash
# The zh-CN branch has one canonical Chinese Markdown source per document.
# Rebuild its static HTML and check it. Original experimental artifacts are not rewritten.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  echo "Usage: ./courses/build-courses.sh (requires Python 3 + markdown-it-py)"
  exit 0
fi
if [[ $# != 0 ]]; then echo "Unexpected arguments" >&2; exit 2; fi
python="${PYTHON:-python3}"
"$python" -B tools/build_course_html.py
"$python" -B tools/build_course_html.py --check
"$python" -B tools/validate_zh_site.py
