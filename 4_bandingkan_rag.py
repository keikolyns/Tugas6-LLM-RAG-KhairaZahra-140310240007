"""
4_bandingkan_rag.py - FITUR TAMBAHAN: Perbandingan otomatis LLM tanpa RAG vs dengan RAG.

Tugas 6 Machine Learning - LLM dengan RAG
Nama : Khaira Zahra Firmansyah | NPM : 140310240007

Algoritma:
1. Baca daftar pertanyaan, ekspektasi user, dan "fakta kunci" dari pertanyaan.json.
2. Untuk setiap pertanyaan:
   a. Kirim ke agent TANPA RAG  -> simpan jawaban + waktu respons.
   b. Kirim ke agent DENGAN RAG -> simpan jawaban + waktu respons + dokumen/halaman sumber.
   c. Hitung Skor Fakta = (jumlah fakta kunci yang muncul di jawaban / total fakta kunci) x 100%.
      Pengecekan memakai pola teks (regular expression) yang tidak peka huruf besar-kecil.
3. Simpan semua hasil ke folder hasil/ dalam format JSON, CSV, dan Markdown (tabel laporan).

Jalankan:
    python 4_bandingkan_rag.py
"""
import csv
import json
import re
import time
from datetime import datetime

import config
from agen import agent_dengan_rag, agent_tanpa_rag, bersihkan, potongan_konteks

HASIL_DIR = config.ROOT / "hasil"
JEDA = 62  # detik


def skor_fakta(jawaban: str, fakta: dict):
    """Kembalikan (skor %, daftar fakta yang ditemukan, daftar fakta yang tidak ditemukan)."""
    teks = jawaban.replace("\u2009", " ").replace("\u202f", " ")
    ada, tidak = [], []
    for nama, pola in fakta.items():
        (ada if re.search(pola, teks, flags=re.I | re.S) else tidak).append(nama)
    return round(100 * len(ada) / len(fakta), 1), ada, tidak


def jalankan(agent, pertanyaan: str):
    t0 = time.perf_counter()
    for percobaan in range(3):  # coba ulang jika terkena batas rate API
        try:
            out = agent.run(pertanyaan)
            if str(getattr(out.status, "value", out.status)) == "error" or '"rate_limit_exceeded"' in str(out.content):
                raise RuntimeError(str(out.content)[:120])
            break
        except Exception as e:  # noqa: BLE001
            print(f"   ! gagal ({str(e)[:120]}); coba lagi dalam 65 detik")
            time.sleep(65)
    else:
        raise RuntimeError("Gagal memanggil model 3 kali berturut-turut")
    waktu = round(time.perf_counter() - t0, 2)
    time.sleep(JEDA)  # jeda agar tidak melewati batas 1000 output token/menit (akun gratis)
    return out, waktu


def main():
    daftar = json.loads((config.ROOT / "pertanyaan.json").read_text(encoding="utf-8"))
    HASIL_DIR.mkdir(exist_ok=True)
    hasil = []

    for item in daftar:
        q = item["pertanyaan"]
        print(f"\n[{item['no']}/{len(daftar)}] {q}")

        out1, t1 = jalankan(agent_tanpa_rag(), q)  # agent baru tiap pertanyaan -> tanpa memori
        j1 = bersihkan(out1.content)
        s1, ada1, tdk1 = skor_fakta(j1, item["fakta_kunci"])
        print(f"   Tanpa RAG : skor {s1}%  ({t1} s)")

        out2, t2 = jalankan(agent_dengan_rag(), q)
        j2 = bersihkan(out2.content)
        s2, ada2, tdk2 = skor_fakta(j2, item["fakta_kunci"])
        sumber = potongan_konteks(out2)
        print(f"   Dengan RAG: skor {s2}%  ({t2} s)  sumber: {', '.join(sumber) or '-'}")

        hasil.append({
            **{k: item[k] for k in ("no", "pertanyaan", "ekspektasi")},
            "tanpa_rag": {"jawaban": j1, "skor_fakta": s1, "fakta_ada": ada1, "fakta_tidak_ada": tdk1, "waktu_s": t1},
            "dengan_rag": {"jawaban": j2, "skor_fakta": s2, "fakta_ada": ada2, "fakta_tidak_ada": tdk2, "waktu_s": t2,
                           "sumber": sumber},
        })

    meta = {"model": config.MODEL_ID, "embedder": config.EMBEDDER_ID, "top_k": config.TOP_K,
            "search_type": config.SEARCH_TYPE, "waktu_uji": datetime.now().strftime("%Y-%m-%d %H:%M")}
    simpan(hasil, meta, HASIL_DIR)


def simpan(hasil, meta, folder):
    """Hitung rata-rata skor lalu simpan hasil ke JSON, CSV, dan Markdown."""
    HASIL_DIR = folder
    rata1 = round(sum(h["tanpa_rag"]["skor_fakta"] for h in hasil) / len(hasil), 1)
    rata2 = round(sum(h["dengan_rag"]["skor_fakta"] for h in hasil) / len(hasil), 1)
    meta.update({"rata_skor_tanpa_rag": rata1, "rata_skor_dengan_rag": rata2})

    (HASIL_DIR / "hasil_perbandingan.json").write_text(
        json.dumps({"meta": meta, "hasil": hasil}, ensure_ascii=False, indent=2), encoding="utf-8")

    with open(HASIL_DIR / "hasil_perbandingan.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["No", "Prompt/Pertanyaan", "Ekspektasi User", "Qwen3.8:27B", "Qwen3.8:27B + RAG",
                    "Skor Fakta Tanpa RAG (%)", "Skor Fakta Dengan RAG (%)", "Sumber RAG"])
        for h in hasil:
            w.writerow([h["no"], h["pertanyaan"], h["ekspektasi"], h["tanpa_rag"]["jawaban"],
                        h["dengan_rag"]["jawaban"], h["tanpa_rag"]["skor_fakta"], h["dengan_rag"]["skor_fakta"],
                        "; ".join(h["dengan_rag"]["sumber"])])

    sel = lambda s: s.replace("|", "\\|").replace("\n", "<br>")  # noqa: E731
    md = [f"# Hasil Perbandingan LLM Tanpa RAG vs Dengan RAG",
          f"Khaira Zahra Firmansyah (140310240007) - model `{meta['model']}` - pencarian `{meta.get('search_type')}` "
          f"- diuji {meta['waktu_uji']}", "",
          "| No | Prompt/Pertanyaan | Ekspektasi User | Qwen3.8:27B | Qwen3.8:27B + RAG |", "|---|---|---|---|---|"]
    for h in hasil:
        md.append(f"| {h['no']} | {sel(h['pertanyaan'])} | {sel(h['ekspektasi'])} | {sel(h['tanpa_rag']['jawaban'])} "
                  f"| {sel(h['dengan_rag']['jawaban'])} |")
    md += ["", "## Skor Fakta Kunci", "", "| No | Tanpa RAG | Dengan RAG | Waktu Tanpa RAG (s) | Waktu Dengan RAG (s) |",
           "|---|---|---|---|---|"]
    for h in hasil:
        md.append(f"| {h['no']} | {h['tanpa_rag']['skor_fakta']}% | {h['dengan_rag']['skor_fakta']}% | "
                  f"{h['tanpa_rag']['waktu_s']} | {h['dengan_rag']['waktu_s']} |")
    md.append(f"| **Rata-rata** | **{rata1}%** | **{rata2}%** | | |")
    (HASIL_DIR / "hasil_perbandingan.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print(f"\nRata-rata skor fakta: tanpa RAG {rata1}% | dengan RAG {rata2}%")
    print(f"Hasil disimpan di folder '{HASIL_DIR.name}/' (JSON, CSV, Markdown).")


if __name__ == "__main__":
    main()
