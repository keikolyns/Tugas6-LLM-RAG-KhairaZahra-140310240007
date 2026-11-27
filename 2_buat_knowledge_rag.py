"""
2_buat_knowledge_rag.py - Membuat knowledge base (indexing) dari PDF.

Tugas 6 Machine Learning - LLM dengan RAG
Nama : Khaira Zahra Firmansyah | NPM : 140310240007

Alur:
1. Baca PDF gabungan (data/Knowledge_Lubang_Hitam.pdf) halaman per halaman.
2. Potong teks menjadi beberapa chunk.
3. Ubah setiap chunk menjadi vektor (embedding) 384 dimensi.
4. Simpan vektor + teks ke database LanceDB (token/lancedb, tabel "lubang_hitam").

Jalankan sekali saja (atau ulangi jika isi PDF berubah):
    python 2_buat_knowledge_rag.py
"""
from agno.knowledge.reader.pdf_reader import PDFReader

import config


def main():
    if not config.PDF_KNOWLEDGE.exists():
        raise FileNotFoundError(f"PDF tidak ditemukan: {config.PDF_KNOWLEDGE}")

    print(f"[1/2] Membaca dan meng-embed: {config.PDF_KNOWLEDGE.name}")
    knowledge = config.buat_knowledge()
    knowledge.insert(
        name=config.KNOWLEDGE_NAME,
        path=str(config.PDF_KNOWLEDGE),
        reader=PDFReader(),
        upsert=True,
    )

    print("[2/2] Uji pencarian: 'berapa suhu Hawking lubang hitam bermassa Matahari?'")
    hasil = knowledge.search("berapa suhu Hawking lubang hitam bermassa Matahari?", max_results=3)
    for i, doc in enumerate(hasil, 1):
        potongan = " ".join(doc.content.split())[:160]
        print(f"   {i}. {potongan}...")
    print(f"\nSelesai. Knowledge tersimpan di '{config.LANCEDB_URI}', tabel '{config.TABLE_NAME}'.")


if __name__ == "__main__":
    main()
