#!/usr/bin/env bash
# Syntax-Prüfung ohne Abhängigkeiten: JS aus src/index.html und den Python-Proxy.
set -euo pipefail
cd "$(dirname "$0")/.."
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT

python3 - "$tmp/app.js" <<'PY'
import re, sys
html = open("src/index.html", encoding="utf-8").read()
scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
assert scripts, "kein <script> in src/index.html gefunden"
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(scripts))
PY
node --check "$tmp/app.js" && echo "OK  src/index.html (JavaScript)"

python3 -m py_compile tools/proxy.py && echo "OK  tools/proxy.py"

grep -q "Inoffizielles Community-Tool" src/index.html && echo "OK  Footer-Hinweis vorhanden"
