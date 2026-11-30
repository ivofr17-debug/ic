#!/usr/bin/env python3
"""Gera claude/dist.html: a versão da IC que vive dentro do Claude, com os dados de data/ embutidos.
Uso (a partir da raiz do repositório): python3 claude/build.py"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
load = lambda f: json.loads((root / "data" / f).read_text(encoding="utf-8"))
data = {"news": load("news.json"), "weekly": load("weekly.json"), "ciencia": load("ciencia.json")}
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
tpl = (root / "claude" / "template.html").read_text(encoding="utf-8")
assert tpl.count("/*__DATA__*/null") == 1
out = root / "claude" / "dist.html"
out.write_text(tpl.replace("/*__DATA__*/null", blob), encoding="utf-8")
print(out, out.stat().st_size, "bytes")
