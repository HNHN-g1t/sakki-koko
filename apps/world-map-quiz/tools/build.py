"""src/template.html に世界地図のデータ（__PATHS__ ← data/paths.json。tools/build_world.py で作る）と
地形の形（__TERRAIN__ ← data/terrain.json。tools/build_terrain.py で作る）を埋め込んで index.html を作る。

使い方:  python3 tools/build.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
template = (ROOT / "src" / "template.html").read_text(encoding="utf-8")
for key, file in (("__PATHS__", "paths.json"), ("__TERRAIN__", "terrain.json")):
    assert template.count(key) == 1, f"template に {key} が1つだけ必要"
    template = template.replace(key, (ROOT / "data" / file).read_text(encoding="utf-8"))
out = ROOT / "index.html"
# Windows でも改行を LF にそろえる（どの端末でビルドしても同じ出力になるように）
out.write_bytes(template.encode("utf-8"))  # Python 3.9 でも動くように（write_text の newline は 3.10 から）
print(f"wrote {out} ({out.stat().st_size:,} bytes)")
