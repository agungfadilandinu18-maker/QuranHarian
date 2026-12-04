"""Gabungkan data hasil unduh_data.py menjadi satu file HTML offline."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "app/src/main/assets"
data = {}
for f in (ASSETS / "data").rglob("*.json"):
    key = "/" + f.relative_to(ASSETS / "data").with_suffix("").as_posix()
    data[key] = json.loads(f.read_text(encoding="utf-8"))["data"]
if len(data) != 229:
    sys.exit("Data belum lengkap. Jalankan dulu tools/unduh_data.py")
blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
html = (ASSETS / "index.html").read_text(encoding="utf-8")
html = html.replace("<script>", "<script>window.DATA=" + blob + "</script>\n<script>", 1)
(ROOT / "quran-offline.html").write_text(html, encoding="utf-8")
print("Selesai: quran-offline.html")
