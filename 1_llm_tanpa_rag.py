"""
1_llm_tanpa_rag.py - Bertanya ke LLM TANPA RAG.

Tugas 6 Machine Learning - LLM dengan RAG
Nama : Khaira Zahra Firmansyah | NPM : 140310240007

Cara pakai:
    python 1_llm_tanpa_rag.py                         -> memakai pertanyaan contoh
    python 1_llm_tanpa_rag.py "Apa itu Gaia BH3?"     -> pertanyaan sendiri
"""
import sys

from agen import agent_tanpa_rag

PERTANYAAN_CONTOH = "Berapa suhu Hawking lubang hitam bermassa satu Matahari?"

if __name__ == "__main__":
    pertanyaan = " ".join(sys.argv[1:]) or PERTANYAAN_CONTOH
    print(f"Pertanyaan: {pertanyaan}\n")
    agent_tanpa_rag().print_response(pertanyaan, stream=True)
