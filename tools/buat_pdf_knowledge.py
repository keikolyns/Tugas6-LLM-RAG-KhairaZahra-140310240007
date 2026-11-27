# -*- coding: utf-8 -*-
"""
Membuat 3 file PDF pengetahuan + 1 PDF gabungan (knowledge untuk RAG).

Penulis : Khaira Zahra Firmansyah (140310240007)
Jalankan: python tools/buat_pdf_knowledge.py
Output  : data/sumber/Dokumen_1..3.pdf  dan  data/Knowledge_Lubang_Hitam.pdf
"""
import re
import sys
from pathlib import Path

from pypdf import PdfWriter
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (PageBreak, Paragraph, SimpleDocTemplate, Spacer,
                                Table, TableStyle)

sys.path.insert(0, str(Path(__file__).parent))
from isi_dokumen import DOKUMEN  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT_SUMBER = ROOT / "data" / "sumber"
OUT_GABUNG = ROOT / "data" / "Knowledge_Lubang_Hitam.pdf"

NAMA = "Khaira Zahra Firmansyah"
NPM = "140310240007"

# ---------------------------------------------------------------- font
FONT_DIR = Path("/System/Library/Fonts/Supplemental")
pdfmetrics.registerFont(TTFont("TNR", str(FONT_DIR / "Times New Roman.ttf")))
pdfmetrics.registerFont(TTFont("TNR-B", str(FONT_DIR / "Times New Roman Bold.ttf")))
pdfmetrics.registerFont(TTFont("TNR-I", str(FONT_DIR / "Times New Roman Italic.ttf")))
pdfmetrics.registerFont(TTFont("UNI", str(FONT_DIR / "Arial Unicode.ttf")))
pdfmetrics.registerFontFamily("TNR", normal="TNR", bold="TNR-B", italic="TNR-I", boldItalic="TNR-B")

SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def fmt(t: str) -> str:
    """Ubah notasi ASCII (10^-11, M_sun, hbar, pi, ...) menjadi simbol fisika yang rapi."""
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">=", "≥").replace(">", "&gt;")
    t = re.sub(r"\bhbar\b", "ħ", t)
    t = re.sub(r"\bpi\b", "π", t)
    t = re.sub(r"\bsqrt\b", "√", t)
    t = re.sub(r"\bkappa\b", "κ", t)
    t = re.sub(r"\bOmega\b", "Ω", t)
    t = re.sub(r"\bPhi\b", "Φ", t)
    t = re.sub(r"\bDelta\b", "Δ", t)
    t = re.sub(r"\bdtau\b", "dτ", t)
    t = t.replace(" x 10", " × 10").replace(" ~ ", " ≈ ")
    t = re.sub(r"\^(-?\d+)", lambda m: '<font name="UNI">' + m.group(1).translate(SUP) + "</font>", t)
    t = t.replace("M_sun", 'M<font name="UNI">☉</font>')
    t = re.sub(r"_(s|BH|H|P|B|evap)\b", r"<sub>\1</sub>", t)
    return t


# ---------------------------------------------------------------- style
S = {
    "judul": ParagraphStyle("judul", fontName="TNR-B", fontSize=15, leading=19, alignment=TA_CENTER, spaceAfter=4),
    "sub": ParagraphStyle("sub", fontName="TNR-I", fontSize=11.5, leading=15, alignment=TA_CENTER, spaceAfter=4),
    "penulis": ParagraphStyle("penulis", fontName="TNR", fontSize=10.5, leading=13, alignment=TA_CENTER,
                              textColor=colors.HexColor("#444444"), spaceAfter=14),
    "h": ParagraphStyle("h", fontName="TNR-B", fontSize=12.5, leading=16, spaceBefore=10, spaceAfter=4),
    "p": ParagraphStyle("p", fontName="TNR", fontSize=11.5, leading=16, alignment=TA_JUSTIFY, spaceAfter=6),
    "eq": ParagraphStyle("eq", fontName="TNR-I", fontSize=12, leading=18, alignment=TA_CENTER,
                         spaceBefore=2, spaceAfter=8),
    "li": ParagraphStyle("li", fontName="TNR", fontSize=11.5, leading=16, alignment=TA_JUSTIFY,
                         leftIndent=16, bulletIndent=4, spaceAfter=3),
    "cell": ParagraphStyle("cell", fontName="TNR", fontSize=10.5, leading=13),
    "cellh": ParagraphStyle("cellh", fontName="TNR-B", fontSize=10.5, leading=13, textColor=colors.white),
    "ref": ParagraphStyle("ref", fontName="TNR", fontSize=10, leading=13, leftIndent=16, firstLineIndent=-16,
                          spaceAfter=3),
}
BIRU = colors.HexColor("#1F3864")


def tabel(rows, lebar):
    data = []
    for i, r in enumerate(rows):
        cells = [c.strip() for c in r.split("|")]
        st = S["cellh"] if i == 0 else S["cell"]
        data.append([Paragraph(fmt(c), st) for c in cells])
    n = len(data[0])
    w = [lebar / n] * n
    t = Table(data, colWidths=w, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BIRU),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#808080")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#EEF2F8")]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def footer(canvas, doc):
    # Footer memuat nama dokumen sehingga setiap chunk RAG tetap "tahu" asal dokumennya.
    canvas.saveState()
    canvas.setFont("TNR", 9)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(2.5 * cm, 1.4 * cm, f"[{doc.title}]")
    canvas.drawRightString(A4[0] - 2.5 * cm, 1.4 * cm, f"Halaman {doc.page}")
    canvas.restoreState()


def story_dokumen(d, lebar):
    st = [Paragraph(fmt(d["judul"]), S["judul"]), Paragraph(fmt(d["subjudul"]), S["sub"]),
          Paragraph(f"Disusun oleh {NAMA} (NPM {NPM}) - Program Studi Fisika, FMIPA, Universitas Padjadjaran",
                    S["penulis"])]
    for head, paras in d["bagian"]:
        st.append(Paragraph(fmt(head), S["h"]))
        buf = []
        for x in paras + ["<END>"]:
            if x.startswith("TABLE:"):
                buf.append(x[6:])
                continue
            if buf:
                st += [tabel(buf, lebar), Spacer(1, 8)]
                buf = []
            if x == "<END>":
                break
            if x.startswith("EQ:"):
                st.append(Paragraph(fmt(x[3:].strip()), S["eq"]))
            elif x.startswith("BULLET:"):
                st.append(Paragraph(fmt(x[7:].strip()), S["li"], bulletText="•"))
            else:
                st.append(Paragraph(fmt(x), S["p"]))
    st.append(Paragraph("Referensi", S["h"]))
    for i, r in enumerate(d["referensi"], 1):
        st.append(Paragraph(fmt(f"[{i}] {r}"), S["ref"]))
    return st


def buat_pdf(path, story, title):
    doc = SimpleDocTemplate(str(path), pagesize=A4, leftMargin=2.5 * cm, rightMargin=2.5 * cm,
                            topMargin=2.3 * cm, bottomMargin=2.3 * cm, title=title, author=f"{NAMA} ({NPM})")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


def main():
    OUT_SUMBER.mkdir(parents=True, exist_ok=True)
    lebar = A4[0] - 5 * cm
    paths = []
    for d in DOKUMEN:
        p = OUT_SUMBER / d["file"]
        buat_pdf(p, story_dokumen(d, lebar), d["judul"])
        paths.append(p)
        print("OK", p.relative_to(ROOT))

    # Halaman sampul untuk PDF gabungan
    sampul = OUT_SUMBER.parent / "_sampul.pdf"
    st = [Spacer(1, 4 * cm),
          Paragraph("KUMPULAN PENGETAHUAN (KNOWLEDGE BASE) RAG", S["judul"]),
          Paragraph("LUBANG HITAM: TEORI DAN PENGAMATAN", S["judul"]), Spacer(1, 10),
          Paragraph("Tugas 6 - LLM dengan RAG, Mata Kuliah Machine Learning", S["sub"]), Spacer(1, 1.5 * cm),
          Paragraph("Daftar isi file yang digabungkan:", S["h"])]
    for i, d in enumerate(DOKUMEN, 1):
        st.append(Paragraph(fmt(f"{d['judul']}: {d['subjudul']}"), S["li"], bulletText=f"{i}."))
    st += [Spacer(1, 2.5 * cm),
           Paragraph(f"<b>Disusun oleh:</b><br/>{NAMA}<br/>NPM {NPM}", ParagraphStyle(
               "c", parent=S["p"], alignment=TA_CENTER)), Spacer(1, 1 * cm),
           Paragraph("Program Studi Fisika<br/>Fakultas Matematika dan Ilmu Pengetahuan Alam<br/>"
                     "Universitas Padjadjaran<br/>2026", ParagraphStyle("c2", parent=S["p"], alignment=TA_CENTER))]
    buat_pdf(sampul, st, "Sampul Knowledge")

    w = PdfWriter()
    for p in [sampul] + paths:
        w.append(str(p))
    w.add_metadata({"/Title": "Knowledge Base RAG - Lubang Hitam", "/Author": f"{NAMA} ({NPM})"})
    with open(OUT_GABUNG, "wb") as f:
        w.write(f)
    sampul.unlink()
    print("OK", OUT_GABUNG.relative_to(ROOT), "-", len(w.pages), "halaman")


if __name__ == "__main__":
    main()
