"""
config.py - Pengaturan bersama untuk semua script.

Tugas 6 Machine Learning - LLM dengan RAG
Nama : Khaira Zahra Firmansyah
NPM  : 140310240007

Semua script memakai nilai di file ini agar konsisten:
model LLM yang SAMA, lokasi database yang SAMA, dan model embedding yang SAMA.
"""
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")  # membaca GROQ_API_KEY dari file .env

# ---------------------------------------------------------------------------
# 1. Model LLM (Groq). Model yang sama dipakai untuk mode TANPA dan DENGAN RAG
#    agar perbandingannya adil.
# ---------------------------------------------------------------------------
MODEL_ID = "qwen/qwen3.8-27b"
# Akun Groq gratis dibatasi 1000 output token per menit, jadi panjang jawaban dibatasi
# dan script perbandingan memberi jeda antar-permintaan.
MAX_TOKENS = 480

# ---------------------------------------------------------------------------
# 2. Knowledge base
# ---------------------------------------------------------------------------
PDF_KNOWLEDGE = ROOT / "data" / "Knowledge_Lubang_Hitam.pdf"  # 1 PDF gabungan dari 3 file
LANCEDB_URI = str(ROOT / "token" / "lancedb")                  # lokasi database vektor lokal
TABLE_NAME = "lubang_hitam"                                    # nama tabel di LanceDB
KNOWLEDGE_NAME = "Knowledge-Lubang-Hitam"

# Model embedding multibahasa (mendukung Bahasa Indonesia), dimensi vektor 384.
# Default Agno (all-MiniLM-L6-v2) hanya dilatih untuk Bahasa Inggris.
EMBEDDER_ID = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
EMBEDDER_DIM = 384

# Jumlah potongan (chunk) teratas yang diambil setiap kali pencarian.
TOP_K = 5

# Jenis pencarian: "hybrid" = gabungan pencarian makna (vektor) + pencarian kata kunci (full-text).
# Percobaan 1 memakai "vector" saja dan gagal menemukan nama khusus "Gaia BH3",
# sehingga pada percobaan 2 diganti menjadi "hybrid".
SEARCH_TYPE = "hybrid"

# ---------------------------------------------------------------------------
# 3. Instruksi untuk agent
# ---------------------------------------------------------------------------
INSTRUKSI_UMUM = [
    "Jawab dalam Bahasa Indonesia yang formal, jelas, dan ringkas (maksimal sekitar 150 kata).",
    "Sertakan angka dan satuan jika pertanyaan menanyakan nilai.",
    "Jangan gunakan LaTeX; tulis rumus dengan teks biasa, misalnya r_s = 2GM/c^2.",
]

INSTRUKSI_RAG = INSTRUKSI_UMUM + [
    "SELALU cari informasi di knowledge base terlebih dahulu sebelum menjawab.",
    "Jawab berdasarkan isi knowledge base. Jika informasi tidak ada di knowledge base, katakan dengan jujur.",
    "Di akhir jawaban, tulis 'Sumber:' diikuti nama dokumen yang dipakai (misalnya Dokumen 3).",
]


def buat_embedder():
    """Membuat objek embedder yang sama untuk proses indexing dan pencarian."""
    from agno.knowledge.embedder.sentence_transformer import SentenceTransformerEmbedder

    return SentenceTransformerEmbedder(id=EMBEDDER_ID, dimensions=EMBEDDER_DIM)


def buat_knowledge():
    """Membuat objek Knowledge yang terhubung ke tabel LanceDB."""
    from agno.knowledge.knowledge import Knowledge
    from agno.vectordb.lancedb import LanceDb, SearchType

    return Knowledge(
        name=KNOWLEDGE_NAME,
        vector_db=LanceDb(
            table_name=TABLE_NAME,
            uri=LANCEDB_URI,
            search_type=SearchType(SEARCH_TYPE),
            embedder=buat_embedder(),
        ),
        max_results=TOP_K,
    )
