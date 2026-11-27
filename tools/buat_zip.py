# -*- coding: utf-8 -*-
"""
Membuat file ZIP pengumpulan tugas (tanpa .env, .venv, dan database lokal).

Penulis: Khaira Zahra Firmansyah (140310240007)
Jalankan: python tools/buat_zip.py
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAMA = ROOT.name  # Tugas6_LLM-RAG_KhairaZahra_140310240007
ZIP = ROOT.parent / f"{NAMA}.zip"

DIKECUALIKAN_FOLDER = {".venv", "token", "__pycache__", ".git", ".idea", ".vscode"}
DIKECUALIKAN_FILE = {".env", ".DS_Store"}


def daftar_file():
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if p.is_dir() or any(x in DIKECUALIKAN_FOLDER for x in rel.parts) or p.name in DIKECUALIKAN_FILE:
            continue
        yield p, rel


if __name__ == "__main__":
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for p, rel in daftar_file():
            z.write(p, Path(NAMA) / rel)
            print("  +", rel)
    print(f"OK {ZIP} ({ZIP.stat().st_size / 1024:.0f} KB)")
