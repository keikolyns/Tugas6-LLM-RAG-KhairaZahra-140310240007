# Tugas 6 – LLM dengan RAG (*Retrieval-Augmented Generation*)

| | |
| --- | --- |
| **Nama** | Khaira Zahra Firmansyah |
| **NPM** | 140310240007 |
| **Mata Kuliah** | Machine Learning |
| **Program Studi** | Fisika, FMIPA, Universitas Padjadjaran |

Repositori ini membandingkan jawaban **model LLM yang sama** (`qwen/qwen3.8-27b` melalui Groq) **tanpa RAG** dan
**dengan RAG**. *Knowledge* yang dipakai adalah **1 PDF gabungan dari 3 file** bertopik **lubang hitam**. Kode
dikembangkan dari repositori praktikum
[adhiar/Machine-Learning-101 – Modul-6-LLM+Agno](https://github.com/adhiar/Machine-Learning-101/tree/main/Modul-6-LLM%2BAgno).

## Isi Repositori

```text
Tugas6-LLM-RAG-KhairaZahra-140310240007/
├── Tugas6_LLM_RAG_KhairaZahra_140310240007.ipynb   ← notebook utama (semua langkah + keluaran)
├── Laporan_Tugas6_LLM-RAG_KhairaZahra_140310240007.pdf   ← laporan
├── pertanyaan.json            ← 6 pertanyaan uji, ekspektasi user, dan fakta kunci
├── data/
│   ├── Knowledge_Lubang_Hitam.pdf     ← 1 PDF gabungan (dipakai RAG)
│   ├── sumber/                        ← 3 file knowledge (Dokumen 1, 2, 3)
│   └── jurnal_referensi/              ← 5 jurnal/catatan kuliah asli (open access) sumber isi knowledge
├── hasil/
│   ├── hasil_perbandingan.json/.csv/.md        ← percobaan 2 (hybrid search, hasil akhir)
│   └── percobaan1_vector_search/               ← percobaan 1 (vector search)
├── tools/                     ← pembuat 3 PDF knowledge (isi_dokumen.py, buat_pdf_knowledge.py)
├── tutorial_asli/             ← salinan file tutorial dari repositori praktikum (acuan)
├── requirements.txt
├── .env.example               ← contoh .env (API key asli TIDAK diunggah)
└── .gitignore
```

## Sumber *Knowledge*

| File *knowledge* | Isi pokok | Sumber utama (folder `data/jurnal_referensi/`) |
| --- | --- | --- |
| Dokumen 1 – Dasar Teori Lubang Hitam | radius Schwarzschild, bola foton, ISCO, teorema tanpa rambut, klasifikasi | Townsend (1997), *Black Holes*, arXiv:gr-qc/9707012 |
| Dokumen 2 – Termodinamika dan Radiasi Hawking | teorema luas, entropi, suhu Hawking, penguapan | Wald (2001), *Living Rev. Relativ.* 4, 6 |
| Dokumen 3 – Pengamatan Lubang Hitam | GW150914, GW231123, GW250114, EHT (M87*, Sgr A*), Gaia BH3 | Abbott dkk. (2016) *PRL* 116, 061102; EHT (2019) *ApJL* 875, L1; Gaia Collaboration (2024) *A&A* 686, L2 |

Data GW231123 dan GW250114 merujuk pada paper resmi LIGO-Virgo-KAGRA: arXiv:2507.08219 (*ApJL* 993, L25) dan
arXiv:2509.08054 (*PRL*, 2025).

## Cara Menjalankan

```bash
python3.12 -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env               # lalu isi GROQ_API_KEY dari https://console.groq.com/keys
```

Buka `Tugas6_LLM_RAG_KhairaZahra_140310240007.ipynb` (Jupyter/VS Code), pilih kernel dari `.venv`, lalu jalankan
semua sel dari atas. Urutan notebook:

1. Persiapan (paket, `.env`, pengaturan)
2. *Knowledge*: 3 file → 1 PDF
3. *Indexing*: PDF → *chunk* → *embedding* → LanceDB
4. LLM **tanpa** RAG
5. LLM **dengan** RAG
6. Fitur tambahan: penilai otomatis (skor fakta kunci)
7. Percobaan 1 (*vector search*) vs percobaan 2 (*hybrid search*)

> Akun Groq gratis dibatasi 1.000 token keluaran dan 7.000 token masukan per menit, sehingga jawaban dibatasi 480 token,
> agen RAG hanya mencari satu kali per pertanyaan, dan ada jeda 62 detik antar-permintaan.

## Fitur Tambahan: Penilai Otomatis

Program menanyakan 6 pertanyaan yang sama ke LLM tanpa RAG dan dengan RAG, lalu memberi nilai otomatis:

**Skor Fakta = (jumlah fakta kunci yang muncul ÷ jumlah seluruh fakta kunci) × 100%**

Fakta kunci setiap pertanyaan ditulis di `pertanyaan.json` berdasarkan isi dokumen *knowledge*. Program juga mencatat
waktu respons dan dokumen sumber yang diambil oleh RAG.

## Hasil

| No | Pertanyaan | Tanpa RAG | RAG *vector* (P1) | RAG *hybrid* (P2) |
| --- | --- | --- | --- | --- |
| 1 | Radius Schwarzschild, bola foton, ISCO | 100% | 100% | 100% |
| 2 | Suhu Hawking dan penguapan | 100% | 100% | 100% |
| 3 | Data GW150914 | 66,7% | 100% | 83,3% |
| 4 | GW231123, GW250114, teorema luas | 20% | 100% | 100% |
| 5 | Gaia BH3 | 16,7% | 0% | 100% |
| 6 | M87* vs Sgr A* (EHT) | 50% | 83,3% | 83,3% |
| | **Rata-rata** | **58,9%** | **80,6%** | **94,4%** |

Kolom "Tanpa RAG" berasal dari percobaan 2. Penjelasan lengkap ada di laporan PDF.
