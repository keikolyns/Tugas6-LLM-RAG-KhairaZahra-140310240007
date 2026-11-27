"""
agen.py - Pembuat agent LLM (tanpa RAG dan dengan RAG).

Tugas 6 Machine Learning - LLM dengan RAG
Nama : Khaira Zahra Firmansyah | NPM : 140310240007
"""
import re

from agno.agent import Agent
from agno.models.groq import Groq

import config


def agent_tanpa_rag() -> Agent:
    """LLM murni: hanya mengandalkan pengetahuan hasil pelatihan model."""
    return Agent(
        model=Groq(id=config.MODEL_ID, temperature=0.2, max_tokens=config.MAX_TOKENS),
        instructions=config.INSTRUKSI_UMUM,
        markdown=True,
    )


def agent_dengan_rag() -> Agent:
    """LLM + RAG: model yang SAMA, ditambah akses pencarian ke knowledge base (LanceDB)."""
    return Agent(
        model=Groq(id=config.MODEL_ID, temperature=0.2, max_tokens=config.MAX_TOKENS),
        knowledge=config.buat_knowledge(),
        search_knowledge=True,          # agent boleh memanggil tool search_knowledge_base
        tool_call_limit=1,              # satu kali pencarian per pertanyaan (hemat token, batas akun gratis)
        instructions=config.INSTRUKSI_RAG,
        markdown=True,
    )


LATEX = {r"\times": "×", r"\cdot": "·", r"\approx": "≈", r"\sim": "≈", r"\geq": "≥", r"\ge": "≥",
         r"\leq": "≤", r"\le": "≤", r"\propto": "∝", r"\odot": "☉", r"\Delta": "Δ", r"\pi": "π",
         r"\hbar": "ħ", r"\kappa": "κ", r"\rightarrow": "→", r"\to": "→", r"\,": " ", r"\%": "%"}


def bersihkan(teks: str) -> str:
    """Rapikan jawaban model:
    1. hapus blok <think>...</think> (jika model menampilkan proses berpikir);
    2. ubah notasi LaTeX menjadi teks biasa (mis. $6,17 \\times 10^{-8}$ -> 6,17 × 10^-8),
       agar mudah dibaca dan dinilai secara adil.
    """
    teks = re.sub(r"<think>.*?</think>", "", teks or "", flags=re.S)
    teks = re.sub(r"\\text\{([^}]*)\}", r"\1", teks)
    teks = re.sub(r"\\(?:frac)\{([^}]*)\}\{([^}]*)\}", r"(\1)/(\2)", teks)
    for k, v in LATEX.items():
        teks = re.sub(re.escape(k) + r"(?![A-Za-z])", v, teks)
    teks = re.sub(r"\^\{([^}]*)\}", r"^\1", teks)
    teks = re.sub(r"_\{([^}]*)\}", r"_\1", teks)
    teks = teks.replace("M_☉", "M☉").replace("$", "")
    return teks.strip()


def potongan_konteks(run_output) -> list:
    """Ambil daftar dokumen & halaman knowledge yang ditemukan agent (untuk kutipan sumber)."""
    hasil = []
    for t in run_output.tools or []:
        if t.tool_name and "knowledge" in t.tool_name and t.result:
            for m in re.finditer(r"\[(Dokumen \d[^\]]*)\]\s*Halaman\s*(\d+)", t.result):
                label = f"{m.group(1)}, hlm. {m.group(2)}"
                if label not in hasil:
                    hasil.append(label)
    return hasil
