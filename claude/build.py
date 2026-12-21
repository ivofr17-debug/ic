#!/usr/bin/env python3
"""Gera claude/dist.html: a versão da IC que vive dentro do Claude, com os dados de data/ embutidos.
As imagens do radar cultural (images/cultura/) e das obras (images/obras/) entram como data: URI, porque a página do Claude
não carrega imagens de outros sites.
Uso (a partir da raiz do repositório): python3 claude/build.py"""
import base64, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
def load(f, default=None):
    p = root / "data" / f
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default
data = {"news": load("news.json"), "weekly": load("weekly.json"), "ciencia": load("ciencia.json"), "cultura": load("cultura.json")}
for item in (data["cultura"] or {}).get("items", []) + (data["weekly"] or {}).get("obras", []):
    img = item.get("image") or ""
    f = (root / img).resolve()
    if img and not img.startswith(("http:", "https:")) and f.is_relative_to(root) and f.suffix.lower() in (".jpg", ".jpeg") and f.exists():
        item["image_data"] = "data:image/jpeg;base64," + base64.b64encode(f.read_bytes()).decode()
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
tpl = (root / "claude" / "template.html").read_text(encoding="utf-8")
assert tpl.count("/*__DATA__*/null") == 1
out = root / "claude" / "dist.html"
out.write_text(tpl.replace("/*__DATA__*/null", blob), encoding="utf-8")
print(out, out.stat().st_size, "bytes")
