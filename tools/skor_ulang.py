# -*- coding: utf-8 -*-
"""
Menilai ulang file hasil (tanpa memanggil model lagi) memakai fungsi bersihkan() dan
pertanyaan.json terbaru, agar semua percobaan dinilai dengan aturan yang sama.

Penulis : Khaira Zahra Firmansyah (140310240007)
Jalankan: python tools/skor_ulang.py hasil/percobaan1_vector_search
"""
import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from agen import bersihkan  # noqa: E402

banding = importlib.import_module("4_bandingkan_rag")

folder = ROOT / sys.argv[1]
data = json.loads((folder / "hasil_perbandingan.json").read_text(encoding="utf-8"))
fakta = {q["no"]: q["fakta_kunci"] for q in json.loads((ROOT / "pertanyaan.json").read_text(encoding="utf-8"))}
for h in data["hasil"]:
    for mode in ("tanpa_rag", "dengan_rag"):
        x = h[mode]
        x["jawaban"] = bersihkan(x["jawaban"])
        x["skor_fakta"], x["fakta_ada"], x["fakta_tidak_ada"] = banding.skor_fakta(x["jawaban"], fakta[h["no"]])
banding.simpan(data["hasil"], data["meta"], folder)
print(folder.name, "->", data["meta"]["rata_skor_tanpa_rag"], "|", data["meta"]["rata_skor_dengan_rag"])
