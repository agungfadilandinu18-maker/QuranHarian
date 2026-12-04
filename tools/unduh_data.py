"""Unduh teks, terjemahan, dan tafsir ke assets agar APK bisa dipakai offline."""
import json, os, sys, time, urllib.request
from pathlib import Path

API = os.environ.get("QURAN_API", "https://equran.id/api/v2")
OUT = Path(__file__).resolve().parent.parent / "app/src/main/assets/data"

def ambil(path):
    for coba in range(5):
        try:
            req = urllib.request.Request(API + path, headers={"User-Agent": "QuranHarian-build"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.load(r)["data"]
            f = OUT / (path.lstrip("/") + ".json")
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps({"data": data}, ensure_ascii=False), encoding="utf-8")
            time.sleep(0.2)
            return data
        except Exception as e:
            print(f"gagal {path}: {e}", file=sys.stderr)
            time.sleep(3 * (coba + 1))
    sys.exit(f"Tidak bisa mengunduh {path}")

daftar = ambil("/surat")
total = 0
for n in range(1, 115):
    surah = ambil(f"/surat/{n}")
    if len(surah["ayat"]) != daftar[n - 1]["jumlahAyat"]:
        sys.exit(f"Jumlah ayat surah {n} tidak cocok")
    total += len(surah["ayat"])
    ambil(f"/tafsir/{n}")
    print(f"{n}/114")
if len(daftar) != 114 or total != 6236:
    sys.exit(f"Data tidak lengkap: {len(daftar)} surah, {total} ayat")
print("Data lengkap")
