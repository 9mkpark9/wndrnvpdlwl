"""Extract base64 layer images from parallax_forest_fixed (1).html into assets/img/."""
import base64
import re
import sys
from pathlib import Path

SRC = Path("parallax_forest_fixed (1).html")
OUT = Path("assets/img")
OUT.mkdir(parents=True, exist_ok=True)

html = SRC.read_text(encoding="utf-8")

# Pattern: <div class="..." id="LAYER"><img src="data:image/MIME;base64,DATA"
pattern = re.compile(
    r'<div class="[^"]*"[^>]*id="(?P<id>bg|mbt|lp|rbt|lt|rt)"[^>]*>\s*<img src="data:image/(?P<ext>[a-zA-Z]+);base64,(?P<data>[A-Za-z0-9+/=]+)"'
)

found = 0
for m in pattern.finditer(html):
    layer_id = m.group("id")
    ext = m.group("ext").lower()
    if ext == "jpeg":
        ext = "jpg"
    data = m.group("data")
    raw = base64.b64decode(data)
    out_path = OUT / f"forest-{layer_id}.{ext}"
    out_path.write_bytes(raw)
    print(f"  {layer_id:>4}  {ext}  {len(raw):>9,} B  ->  {out_path}")
    found += 1

print(f"\nextracted {found} layers")
