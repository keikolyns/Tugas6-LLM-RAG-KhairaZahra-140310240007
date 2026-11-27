"""
3_llm_dengan_rag.py - Bertanya ke LLM DENGAN RAG (knowledge base LanceDB).

Tugas 6 Machine Learning - LLM dengan RAG
Nama : Khaira Zahra Firmansyah | NPM : 140310240007

Syarat: sudah menjalankan  python 2_buat_knowledge_rag.py

Cara pakai:
    python 3_llm_dengan_rag.py                        -> mode chat interaktif (ketik 'keluar' untuk berhenti)
    python 3_llm_dengan_rag.py "Apa itu Gaia BH3?"    -> satu pertanyaan
"""
import sys

from agen import agent_dengan_rag, bersihkan, potongan_konteks


def tanya(agent, pertanyaan: str):
    hasil = agent.run(pertanyaan)
    print("\n" + bersihkan(hasil.content))
    sumber = potongan_konteks(hasil)
    if sumber:
        print("\n[Konteks yang diambil dari knowledge base]")
        for s in sumber:
            print("  -", s)
    print()


if __name__ == "__main__":
    agent = agent_dengan_rag()
    if len(sys.argv) > 1:
        tanya(agent, " ".join(sys.argv[1:]))
    else:
        print("Chat RAG Lubang Hitam - ketik 'keluar' untuk berhenti.")
        while True:
            q = input("\nAnda: ").strip()
            if q.lower() in {"keluar", "exit", "quit"}:
                break
            if q:
                tanya(agent, q)
