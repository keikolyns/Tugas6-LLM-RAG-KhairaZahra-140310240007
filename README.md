# Tugas 6 – LLM dengan RAG (Retrieval-Augmented Generation)

**Mata Kuliah:** Machine Learning
**Nama:** Khaira Zahra Firmansyah
**NPM:** 140310240007
**Program Studi:** Fisika, FMIPA, Universitas Padjadjaran

Repositori ini membandingkan jawaban **LLM yang sama** (`qwen/qwen3.8-27b` melalui Groq) **tanpa RAG** dan **dengan RAG**.
Knowledge yang dipakai adalah **1 PDF gabungan dari 3 file** dengan topik yang seragam dan spesifik, yaitu
**Lubang Hitam: Teori dan Pengamatan**. Proyek ini dikembangkan dari repositori praktikum
[adhiar/Machine-Learning-101 – Modul-6-LLM+Agno](https://github.com/adhiar/Machine-Learning-101/tree/main/Modul-6-LLM%2BAgno).

---

## 1. Isi Repositori

| File / Folder | Fungsi |
| --- | --- |
| `Laporan_Tugas6_LLM-RAG_KhairaZahra_140310240007.pdf` | **Laporan lengkap** (PDF dari Google Docs). |
| `config.py` | Pengaturan bersama: model LLM, model embedding, lokasi LanceDB, nama tabel, dan instruksi agent. |
| `agen.py` | Membuat agent **tanpa RAG** dan **dengan RAG** (model yang sama). |
| `1_llm_tanpa_rag.py` | Bertanya ke LLM tanpa knowledge. |
| `2_buat_knowledge_rag.py` | Membaca PDF, memotong teks (chunking), membuat embedding, lalu menyimpannya ke LanceDB. |
| `3_llm_dengan_rag.py` | Bertanya ke LLM dengan knowledge (bisa satu pertanyaan atau mode chat). |
| `4_bandingkan_rag.py` | **Fitur tambahan:** perbandingan otomatis + skor fakta kunci + kutipan sumber. |
| `pertanyaan.json` | 6 pertanyaan uji, ekspektasi user, dan daftar fakta kunci. |
| `data/sumber/` | 3 file PDF pengetahuan (Dokumen 1, 2, dan 3). |
| `data/Knowledge_Lubang_Hitam.pdf` | **1 PDF gabungan** (sampul + 3 dokumen) yang dimasukkan ke RAG. |
| `hasil/` | Hasil akhir (percobaan 2, *hybrid search*) dalam format JSON, CSV, dan Markdown. |
| `hasil/percobaan1_vector_search/` | Hasil percobaan 1 (*vector search* saja) sebagai pembanding. |
| `tools/` | Script pembantu: pembuat PDF pengetahuan, penilaian ulang (`skor_ulang.py`), pembuat isi laporan (`buat_laporan_html.py`), dan pembuat ZIP. |
| `tutorial_asli/` | Salinan file tutorial asli dari repositori dosen (sebagai acuan). |
| `.env.example` | Contoh isi file `.env` (API key **tidak** diunggah ke GitHub). |

## 2. Knowledge (3 File → 1 PDF)

| No | File | Isi Pokok |
| --- | --- | --- |
| 1 | `Dokumen_1_Dasar_Teori_Lubang_Hitam.pdf` | Relativitas Umum, radius Schwarzschild, bola foton, ISCO, dilatasi waktu, teorema tanpa rambut, klasifikasi lubang hitam. |
| 2 | `Dokumen_2_Termodinamika_dan_Radiasi_Hawking.pdf` | Teorema luas Hawking, entropi Bekenstein–Hawking, empat hukum mekanika lubang hitam, suhu Hawking, penguapan, paradoks informasi. |
| 3 | `Dokumen_3_Pengamatan_Lubang_Hitam.pdf` | LIGO–Virgo–KAGRA, GW150914, GW190521, GW231123, GW250114, Event Horizon Telescope (M87* dan Sgr A*), Gaia BH1 dan Gaia BH3. |

## 3. Alur Kerja RAG

```text
                (sekali saja)                                    (setiap pertanyaan)
PDF gabungan ─► baca per halaman ─► chunk ─► embedding ─► LanceDB ◄── hybrid search: 5 chunk teratas ◄── pertanyaan
                                                                         │
                                                                         ▼
                                                     pertanyaan + konteks ─► LLM Qwen3.8 27B ─► jawaban + sumber
```

1. **Indexing:** PDF dibaca halaman per halaman lalu dipotong menjadi *chunk*.
2. **Embedding:** setiap chunk diubah menjadi vektor 384 dimensi dengan model multibahasa
   `paraphrase-multilingual-MiniLM-L12-v2`, sehingga cocok untuk teks Bahasa Indonesia.
3. **Penyimpanan:** vektor dan teks disimpan di LanceDB (`token/lancedb`, tabel `lubang_hitam`).
4. **Retrieval (hybrid search):** pertanyaan dicari dengan dua cara sekaligus, yaitu kemiripan makna (vektor) dan
   kecocokan kata kunci (*full-text search*). Hasil keduanya digabung, lalu diambil 5 chunk teratas.
5. **Generation:** chunk tersebut diberikan sebagai konteks kepada LLM untuk menyusun jawaban beserta sumbernya.

## 4. Instalasi

```bash
python3.12 -m venv .venv          # Python 3.11/3.12 disarankan
source .venv/bin/activate         # Windows: .\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Buat file **`.env`** (salin dari `.env.example`) lalu isi dengan API key dari https://console.groq.com/keys:

```dotenv
GROQ_API_KEY=isi_api_key_groq_di_sini
```

## 5. Cara Menjalankan

```bash
python tools/buat_pdf_knowledge.py     # (opsional) membuat ulang 3 PDF + 1 PDF gabungan
python 2_buat_knowledge_rag.py         # membuat knowledge base (wajib sekali sebelum RAG)
python 1_llm_tanpa_rag.py "Apa itu Gaia BH3?"
python 3_llm_dengan_rag.py "Apa itu Gaia BH3?"
python 3_llm_dengan_rag.py             # mode chat interaktif
python 4_bandingkan_rag.py             # perbandingan otomatis 6 pertanyaan (sekitar 13 menit)
```

> Akun Groq gratis dibatasi 1.000 token keluaran dan 7.000 token masukan per menit. Oleh karena itu jawaban dibatasi
> `MAX_TOKENS = 480`, agent RAG hanya melakukan satu kali pencarian per pertanyaan (`tool_call_limit=1`), dan script
> perbandingan memberi jeda 62 detik antar-permintaan serta mencoba ulang otomatis jika terkena batas.

## 6. Fitur Tambahan: Perbandingan Otomatis dan Skor Fakta Kunci

Algoritma `4_bandingkan_rag.py`:

1. Membaca pertanyaan, ekspektasi user, dan **fakta kunci** dari `pertanyaan.json`.
2. Mengirim setiap pertanyaan ke agent **tanpa RAG** dan **dengan RAG**. Keduanya memakai model, suhu (*temperature*),
   dan batas token yang sama, dan agent dibuat baru untuk setiap pertanyaan sehingga tidak ada memori percakapan.
3. Menghitung **Skor Fakta** = (jumlah fakta kunci yang muncul di jawaban ÷ jumlah seluruh fakta kunci) × 100%.
   Pencocokan memakai *regular expression* yang tidak peka huruf besar-kecil.
4. Mencatat waktu respons dan **sumber** (nama dokumen dan halaman) yang diambil RAG.
5. Menyimpan hasil ke `hasil/hasil_perbandingan.json`, `.csv`, dan `.md`.

## 7. Dua Percobaan: Vector Search vs Hybrid Search

| Percobaan | Jenis pencarian | Temuan |
| --- | --- | --- |
| 1 | `vector` (hanya kemiripan makna) | RAG gagal menjawab pertanyaan tentang **Gaia BH3** karena nama khusus seperti "Gaia BH3" kurang terwakili oleh embedding. |
| 2 | `hybrid` (makna + kata kunci) | Potongan dokumen tentang Gaia BH3 berhasil ditemukan, sehingga RAG dapat menjawab dengan benar. |

Jawaban model juga dirapikan oleh fungsi `bersihkan()` (notasi LaTeX diubah menjadi teks biasa), dan kedua percobaan
dinilai ulang dengan aturan yang sama melalui `tools/skor_ulang.py`.

## 8. Hasil

Skor fakta kunci (percobaan 2 = hasil akhir, model `qwen/qwen3.8-27b`):

| No | Pertanyaan | Tanpa RAG | RAG vector (P1) | RAG hybrid (P2) |
| --- | --- | --- | --- | --- |
| 1 | Berapa radius Schwarzschild lubang hitam bermassa satu Matahari, dan di mana letak bola foton serta ISCO-nya? | 100% | 100% | 100% |
| 2 | Berapa suhu Hawking lubang hitam bermassa satu Matahari, dan mengapa lubang hitam bermassa bintang saat ini belum menguap? | 100% | 100% | 100% |
| 3 | Jelaskan data utama peristiwa gelombang gravitasi GW150914. | 66,7% | 100% | 83,3% |
| 4 | Apa itu peristiwa GW231123 dan GW250114, dan apa hubungannya dengan teorema luas Hawking? | 20% | 100% | 100% |
| 5 | Apa itu Gaia BH3 dan mengapa penemuannya penting? | 16,7% | 0% | 100% |
| 6 | Bandingkan citra lubang hitam M87* dan Sagittarius A* yang dihasilkan Event Horizon Telescope. | 50% | 83,3% | 83,3% |
| | **Rata-rata** | **58,9%** | **80,5%** | **94,4%** |

Temuan utama:
- Untuk pengetahuan umum (radius Schwarzschild, suhu Hawking), model tanpa RAG sudah benar, tetapi RAG memberi detail lebih lengkap beserta sumbernya.
- Untuk informasi spesifik dan terbaru (GW231123, GW250114, Gaia BH3), model tanpa RAG menjawab terlalu umum atau **berhalusinasi**. Contohnya, Gaia BH3 disebut berada di rasi Sagittarius dan berjarak 7.500 tahun cahaya, padahal yang benar adalah rasi Aquila dan sekitar 1.926 tahun cahaya. Dengan RAG, jawabannya sesuai dokumen.
- *Hybrid search* memperbaiki kegagalan *vector search* pada nama khusus.

Tabel jawaban lengkap: [`hasil/hasil_perbandingan.md`](hasil/hasil_perbandingan.md) · laporan: [`Laporan_Tugas6_LLM-RAG_KhairaZahra_140310240007.pdf`](Laporan_Tugas6_LLM-RAG_KhairaZahra_140310240007.pdf)
