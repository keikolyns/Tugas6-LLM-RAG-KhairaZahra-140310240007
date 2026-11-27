# -*- coding: utf-8 -*-
"""
Menyusun isi laporan (HTML) untuk ditempel ke Google Docs.
Format mengikuti laporan praktikum penulis: Times New Roman 12 (judul 14), spasi 1,5,
nomor subbab berjenjang, isi paragraf sejajar dengan judul subbab, awal paragraf menjorok,
isi tanpa huruf tebal, istilah asing dicetak miring, dan daftar pustaka gaya Harvard.

Penulis : Khaira Zahra Firmansyah (140310240007)
Jalankan: python tools/buat_laporan_html.py
Output  : hasil/laporan.html
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "hasil" / "hasil_perbandingan.json").read_text(encoding="utf-8"))
P1 = json.loads((ROOT / "hasil" / "percobaan1_vector_search" / "hasil_perbandingan.json").read_text(encoding="utf-8"))
META, HASIL = DATA["meta"], DATA["hasil"]
URL_GITHUB = "https://github.com/keikolyns/Tugas6-LLM-RAG-KhairaZahra-140310240007"

# ------------------------------------------------------------------ gaya
CM = 36  # satu tab = 1,27 cm = 36 pt (Google Docs membaca satuan pt)
BASE = "font-family:'Times New Roman';font-size:12pt;color:#000000;font-weight:normal;font-style:normal;"
JUSTIFY = "line-height:1.5;text-align:justify;"
ANGKA = ["nol", "satu", "dua", "tiga", "empat", "lima", "enam"]


def ind(level):
    """Posisi teks judul (dan isi) untuk tiap tingkat judul, dalam pt."""
    return {1: CM, 2: CM, 3: CM + 18}[level]


def koma(x):
    return f"{x:g}".replace(".", ",")


def e(t):
    return html.escape(t, quote=False)


def ilmiah(t):
    """Notasi fisika: 10^-8 -> superskrip, r_s -> subskrip, M_sun -> M☉."""
    t = t.replace("M_sun", "M☉").replace("M_\\odot", "M☉")
    t = re.sub(r"\^\s*\{?(-?[\d.,]+)\}?", r"<sup>\1</sup>", t)
    t = re.sub(r"\b([rtTkSMA])_(s|H|BH|evap|P|B|ph|ISCO|total)\b", r"\1<sub>\2</sub>", t)
    return t


ASING = ["photon sphere", "innermost stable circular orbit", "chirp", "strain", "dormant", "merger",
         "event horizon", "shadow", "frame dragging", "spin"]


def miring(t):
    for w in ASING:
        t = re.sub(rf"(?<![\w>])({re.escape(w)})(?![\w<])", r"<i>\1</i>", t, flags=re.I)
    return t


def md_ke_html(md):
    """Jawaban model (Markdown) -> HTML sel tabel, tanpa huruf tebal."""
    out = []
    for baris in md.strip().splitlines():
        b = baris.strip()
        if not b or set(b) <= {"-", "|", ":", " "}:
            continue
        b = re.sub(r"^#{1,6}\s*", "", b)
        b = e(b).replace("**", "")
        b = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", b)
        b = re.sub(r"`(.+?)`", r"\1", b)
        if b.startswith("|"):
            b = "; ".join(c.strip() for c in b.strip("|").split("|"))
        b = re.sub(r"^[-*•]\s+", "• ", b)
        out.append(miring(ilmiah(b)))
    return "<br>".join(out)


# ------------------------------------------------------------------ blok
H = []


def judul(level, nomor, teks):
    """Judul bab/subbab: nomor + tab + teks; teks judul berada di posisi ind(level)."""
    kiri = ind(level)
    mulai = 0 if level < 3 else 9  # angka pertama x.x.x sejajar angka kedua x.x
    atas = "12pt" if level == 1 else "6pt"
    # Catatan: saat menempel, Google Docs menambahkan |text-indent| negatif ke margin kiri,
    # sehingga margin ditulis = posisi angka, dan text-indent = -(jarak angka ke judul).
    H.append(f'<p style="{BASE}font-weight:bold;line-height:1.5;margin:{atas} 0 0 {mulai}pt;'
             f'text-indent:-{kiri - mulai}pt;">{nomor}\t{teks}</p>')


def par(teks, level=2):
    """Paragraf isi: sejajar huruf pertama judul, baris pertama menjorok satu tab."""
    H.append(f'<p style="{BASE}{JUSTIFY}margin:0 0 0 {ind(level)}pt;text-indent:{CM}pt;">{teks}</p>')


def daftar(items, level=2):
    """Daftar bernomor: angka sejajar isi paragraf, teks menggantung."""
    for k, t in enumerate(items, 1):  # angka di ind(level), teks di ind(level) + 18 pt
        H.append(f'<p style="{BASE}{JUSTIFY}margin:0 0 0 {ind(level)}pt;text-indent:-18pt;">{k}.\t{t}</p>')


def persamaan(teks, nomor, level=2):
    H.append(f'<p style="{BASE}line-height:1.5;text-align:center;margin:4pt 0 4pt {ind(level)}pt;">'
             f'{teks}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;...({nomor})</p>')


def tabel(nomor, ket, header, rows, lebar, level=2):
    H.append(f'<p style="{BASE}line-height:1.15;text-align:center;margin:8pt 0 4pt {ind(level)}pt;">'
             f'<b>Tabel {nomor}</b> {ket}</p>')
    td = f"{BASE}line-height:1.0;border:1px solid #000000;padding:2pt 4pt;vertical-align:top;text-align:left;"
    th = td + "text-align:center;vertical-align:middle;"
    s = '<table style="border-collapse:collapse;width:100%;">'
    s += "<tr>" + "".join(f'<td style="{th}width:{w}%;">{h}</td>' for h, w in zip(header, lebar)) + "</tr>"
    for r in rows:
        s += "<tr>" + "".join(f'<td style="{td}width:{w}%;">{c}</td>' for c, w in zip(r, lebar)) + "</tr>"
    H.append(s + "</table>")
    H.append(f'<p style="{BASE}line-height:1.0;margin:0;">&nbsp;</p>')


def i(t):
    return f"<i>{t}</i>"


# ------------------------------------------------------------------ angka
r1, r2 = META["rata_skor_tanpa_rag"], META["rata_skor_dengan_rag"]
p1b = P1["meta"]["rata_skor_dengan_rag"]
n = len(HASIL)
menang = sum(h["dengan_rag"]["skor_fakta"] > h["tanpa_rag"]["skor_fakta"] for h in HASIL)
seri = sum(h["dengan_rag"]["skor_fakta"] == h["tanpa_rag"]["skor_fakta"] for h in HASIL)
w1 = koma(round(sum(h["tanpa_rag"]["waktu_s"] for h in HASIL) / n, 1))
w2 = koma(round(sum(h["dengan_rag"]["waktu_s"] for h in HASIL) / n, 1))
LLM, RAG = i("Large Language Model"), i("Retrieval-Augmented Generation")

# ------------------------------------------------------------------ JUDUL
H.append(f'<p style="{BASE}font-size:14pt;font-weight:bold;line-height:1.5;text-align:center;margin:0;">'
         "PERBANDINGAN HASIL GENERATIF <i>LARGE LANGUAGE MODEL</i> TANPA DAN DENGAN <i>RETRIEVAL-AUGMENTED "
         "GENERATION</i> (RAG) PADA TOPIK LUBANG HITAM</p>")
for t in ["&nbsp;", "Laporan Tugas 6 Mata Kuliah <i>Machine Learning</i>", "&nbsp;", "Khaira Zahra Firmansyah",
          "140310240007", "&nbsp;", "Program Studi Fisika", "Fakultas Matematika dan Ilmu Pengetahuan Alam",
          "Universitas Padjadjaran", "2026", "&nbsp;"]:
    H.append(f'<p style="{BASE}line-height:1.5;text-align:center;margin:0;">{t}</p>')

# ------------------------------------------------------------------ 1
judul(1, "1.", "PENDAHULUAN")
judul(2, "1.1", "Latar Belakang")
par(f"Model bahasa besar atau {LLM} (LLM) seperti ChatGPT, Llama, dan Qwen kini banyak dipakai untuk menjawab "
    "pertanyaan, merangkum bacaan, dan membantu menulis. LLM dilatih dengan kumpulan teks yang sangat besar sehingga "
    "dapat menyusun kalimat yang wajar dalam berbagai bahasa (Vaswani dkk., 2017). Akan tetapi, pengetahuan LLM "
    "terbatas pada data yang dipakai saat pelatihan. Jika ditanya tentang hal yang sangat spesifik atau peristiwa "
    "yang terjadi setelah pelatihan, LLM dapat memberikan jawaban yang tidak lengkap, bahkan jawaban yang terdengar "
    "meyakinkan tetapi salah. Gejala ini disebut halusinasi (Ji dkk., 2023).")
par(f"Salah satu cara untuk mengatasi masalah tersebut adalah {RAG} (RAG). Pada RAG, dokumen pengetahuan disimpan "
    "dalam bentuk vektor. Ketika pengguna bertanya, sistem mencari bagian dokumen yang maknanya paling dekat dengan "
    "pertanyaan, lalu bagian tersebut diberikan kepada LLM sebagai bahan jawaban (Lewis dkk., 2020). Dengan cara ini, "
    "LLM dapat menjawab berdasarkan sumber yang jelas tanpa harus dilatih ulang.")
par("Pada tugas ini, RAG diterapkan pada topik lubang hitam. Topik ini dipilih karena berkaitan dengan bidang Fisika "
    "dan banyak memuat nilai numerik, seperti radius Schwarzschild dan suhu Hawking, serta penemuan terbaru tahun "
    "2024–2025, seperti Gaia BH3 dan GW250114. Jawaban dari model yang sama kemudian dibandingkan pada kondisi tanpa "
    "RAG dan dengan RAG.")
judul(2, "1.2", "Tujuan")
daftar(["Membangun sistem RAG menggunakan Agno, Groq, LanceDB, dan SentenceTransformer berdasarkan repositori "
        "praktikum.",
        "Menyusun " + i("knowledge") + " berupa satu PDF yang berasal dari tiga file pengetahuan tentang lubang hitam.",
        f"Membandingkan hasil generatif model {META['model']} tanpa RAG dan dengan RAG.",
        "Membuat fitur tambahan berupa perbandingan otomatis dengan skor fakta kunci dan sumber dokumen."])

# ------------------------------------------------------------------ 2
judul(1, "2.", "DASAR TEORI")
judul(2, "2.1", f"{LLM} (LLM)")
par("LLM adalah model jaringan saraf tiruan berbasis arsitektur " + i("transformer") + " yang dilatih untuk menebak "
    + i("token") + " berikutnya dari sebuah teks. " + i("Token") + " adalah potongan kata, misalnya satu kata utuh "
    "atau sebagian kata (Vaswani dkk., 2017). Karena dilatih dengan data yang sangat banyak, LLM mampu menjawab "
    "berbagai pertanyaan umum. Namun, LLM tidak memiliki akses ke informasi baru setelah pelatihan selesai.")
par(f"Model yang digunakan pada tugas ini adalah {META['model']}, yaitu model Qwen3.8 dengan 27 miliar parameter. "
    "Model ini diakses melalui layanan Groq. Model yang sama dipakai pada kondisi tanpa RAG dan dengan RAG agar "
    "perbandingannya adil.")
judul(2, "2.2", f"{RAG} (RAG)")
par("RAG terdiri atas dua tahap, yaitu " + i("retrieval") + " dan " + i("generation") + ". Pada tahap "
    + i("retrieval") + ", sistem mencari potongan dokumen yang paling relevan dengan pertanyaan. Pada tahap "
    + i("generation") + ", LLM menyusun jawaban menggunakan potongan dokumen tersebut (Lewis dkk., 2020). Cara kerja "
    "ini mirip dengan ujian buka buku. Sebelum menjawab, LLM terlebih dahulu membaca catatan yang berkaitan dengan soal.")
par("Keunggulan RAG adalah pengetahuan model dapat ditambah atau diperbarui cukup dengan mengganti dokumen, tanpa "
    "melatih ulang model. Selain itu, jawaban dapat disertai sumber sehingga kebenarannya mudah diperiksa.")
judul(2, "2.3", f"{i('Embedding')} dan {i('Vector Database')}")
par(i("Embedding") + " adalah representasi teks dalam bentuk deretan angka (vektor). Teks yang maknanya mirip akan "
    "menghasilkan vektor yang letaknya berdekatan (Reimers dan Gurevych, 2019). Pada tugas ini digunakan model "
    "paraphrase-multilingual-MiniLM-L12-v2 yang menghasilkan vektor 384 dimensi dan dapat memahami Bahasa Indonesia. "
    "Vektor tersebut disimpan di LanceDB, yaitu basis data vektor yang berjalan secara lokal (LanceDB, 2026).")
par("Pencarian di basis data vektor dapat dilakukan dengan tiga cara. " + i("Vector search") + " mencari kemiripan "
    "makna, " + i("keyword search") + " atau " + i("full-text search") + " mencari kecocokan kata, sedangkan "
    + i("hybrid search") + " menggabungkan keduanya. " + i("Hybrid search") + " cocok untuk pertanyaan yang memuat "
    "nama khusus, misalnya Gaia BH3 atau GW250114, karena nama tersebut dapat dicocokkan langsung sebagai kata kunci.")
judul(2, "2.4", "Agno dan Groq")
par("Agno adalah " + i("framework") + " Python untuk membuat agen LLM. Jika pengaturan search_knowledge=True "
    "digunakan, agen dapat memanggil alat pencarian " + i("knowledge") + " sendiri sebelum menjawab. Cara ini disebut "
    + i("agentic RAG") + " (Agno, 2026). Groq adalah penyedia layanan inferensi LLM yang cepat. Layanan ini diakses "
    "dengan " + i("API key") + " yang disimpan di file .env (Groq, 2026).")

# ------------------------------------------------------------------ 3
judul(1, "3.", "METODOLOGI")
judul(2, "3.1", "Alat dan Bahan")
par("Alat dan bahan yang digunakan pada tugas ini ditunjukkan pada Tabel 3.1.")
tabel("3.1", "Alat dan bahan", ["Komponen", "Keterangan"], [
    ["Bahasa pemrograman", "Python 3.12 dalam " + i("virtual environment") + " (.venv)"],
    [i("Framework") + " agen", "Agno 3.x"],
    ["LLM", f"{META['model']} melalui Groq API (" + i("temperature") + " 0,2; maksimal 480 token keluaran)"],
    ["Model " + i("embedding"), "paraphrase-multilingual-MiniLM-L12-v2 (384 dimensi)"],
    ["Basis data vektor", "LanceDB lokal (folder token/lancedb, tabel lubang_hitam)"],
    ["Jenis pencarian", "Percobaan 1: " + i("vector search") + "; percobaan 2: " + i("hybrid search")],
    [i("Knowledge"), "Knowledge_Lubang_Hitam.pdf (satu PDF gabungan dari tiga file)"],
    ["Repositori acuan", "adhiar/Machine-Learning-101, Modul-6-LLM+Agno"],
], [32, 68])
judul(2, "3.2", i("Knowledge"))
par(i("Knowledge") + " disusun dari tiga file PDF bertopik lubang hitam yang ditunjukkan pada Tabel 3.2. Ketiga file "
    "digabung menjadi satu PDF setebal 10 halaman, termasuk halaman sampul. Setiap halaman diberi " + i("footer")
    + " berisi nama dokumen agar setiap potongan teks di basis data tetap membawa identitas sumbernya.")
tabel("3.2", "Isi " + i("knowledge") + " lubang hitam", ["No.", "Nama File", "Isi Pokok"], [
    ["1", "Dokumen 1: Dasar Teori Lubang Hitam",
     "Relativitas umum, radius Schwarzschild (r<sub>s</sub> = 2GM/c<sup>2</sup>), bola foton, ISCO, dilatasi waktu, "
     "teorema tanpa rambut, dan klasifikasi lubang hitam."],
    ["2", "Dokumen 2: Termodinamika dan Radiasi Hawking",
     "Teorema luas Hawking, entropi Bekenstein-Hawking, empat hukum mekanika lubang hitam, suhu Hawking, penguapan, "
     "dan paradoks informasi."],
    ["3", "Dokumen 3: Pengamatan Lubang Hitam",
     "LIGO-Virgo-KAGRA, GW150914, GW190521, GW231123, GW250114, Event Horizon Telescope (M87* dan Sgr A*), serta "
     "Gaia BH1 dan Gaia BH3."],
], [8, 34, 58])
judul(2, "3.3", "Langkah Kerja")
daftar([
    "Meng-" + i("clone") + " repositori praktikum, membuat " + i("virtual environment") + ", lalu memasang paket dari "
    "requirements.txt.",
    "Membuat file .env yang berisi GROQ_API_KEY dari console.groq.com. File ini tidak diunggah ke GitHub.",
    "Menyusun tiga file PDF pengetahuan, lalu menggabungkannya menjadi satu PDF.",
    "Melakukan " + i("indexing") + " dengan 2_buat_knowledge_rag.py. PDF dibaca per halaman, dipotong menjadi "
    + i("chunk") + ", diubah menjadi " + i("embedding") + ", lalu disimpan ke LanceDB.",
    "Menjalankan LLM tanpa RAG dengan 1_llm_tanpa_rag.py. Pertanyaan langsung dikirim ke model.",
    "Menjalankan LLM dengan RAG dengan 3_llm_dengan_rag.py. Agen mencari lima " + i("chunk") + " yang paling relevan, "
    "lalu model menjawab berdasarkan " + i("chunk") + " tersebut dan menuliskan sumbernya.",
    f"Melakukan percobaan 1, yaitu menjalankan {ANGKA[n]} pertanyaan uji pada kedua kondisi dengan "
    + i("vector search") + " menggunakan 4_bandingkan_rag.py.",
    "Menganalisis kegagalan percobaan 1, lalu mengganti jenis pencarian menjadi " + i("hybrid search") + ".",
    "Melakukan percobaan 2 dengan " + i("hybrid search") + ". Agen dibatasi satu kali pencarian per pertanyaan agar "
    "tidak melebihi batas akun Groq gratis, yaitu 7.000 token masukan dan 1.000 token keluaran per menit.",
    "Menilai kedua percobaan dengan aturan yang sama menggunakan tools/skor_ulang.py.",
])
judul(2, "3.4", "Fitur Tambahan: Perbandingan Otomatis dan Skor Fakta Kunci")
par("Agar penilaian tidak hanya berdasarkan pendapat pribadi, dibuat fitur tambahan berupa perbandingan otomatis "
    "(4_bandingkan_rag.py). Algoritmanya adalah sebagai berikut.")
daftar([
    "Membaca setiap pertanyaan, ekspektasi pengguna, dan daftar fakta kunci dari file pertanyaan.json.",
    "Mengirim pertanyaan ke agen tanpa RAG dan agen dengan RAG. Kedua agen dibuat baru untuk setiap pertanyaan agar "
    "tidak ada ingatan percakapan sebelumnya. Model, " + i("temperature") + ", dan batas token kedua agen dibuat sama.",
    "Merapikan jawaban model, misalnya mengubah notasi LaTeX menjadi teks biasa.",
    "Memeriksa apakah setiap fakta kunci muncul dalam jawaban menggunakan pola teks (" + i("regular expression") + ").",
    "Menghitung skor fakta menggunakan Persamaan (3.1).",
    "Mencatat waktu respons serta dokumen dan halaman yang diambil RAG sebagai sumber.",
    "Menyimpan hasil ke folder hasil dalam format JSON, CSV, dan Markdown, lalu menghitung skor rata-rata.",
])
persamaan("Skor Fakta = (jumlah fakta kunci yang muncul ÷ jumlah seluruh fakta kunci) × 100%", "3.1")

# ------------------------------------------------------------------ 4
judul(1, "4.", "HASIL DAN PEMBAHASAN")
judul(2, "4.1", "Tabel Perbandingan Jawaban")
par("Tabel 4.1 berisi jawaban asli model pada percobaan 2 yang diuji pada 27 November 2026 pukul 14.55 WIB. Kolom "
    "Qwen3.8:27B berisi jawaban tanpa RAG, sedangkan kolom Qwen3.8:27B + RAG berisi jawaban dengan RAG.")
tabel("4.1", "Perbandingan jawaban LLM tanpa RAG dan dengan RAG",
      ["Prompt/Pertanyaan", "Ekspektasi User", "Qwen3.8:27B", "Qwen3.8:27B + RAG"],
      [[f"{h['no']}. {e(h['pertanyaan'])}", miring(ilmiah(e(h["ekspektasi"]))),
        md_ke_html(h["tanpa_rag"]["jawaban"]), md_ke_html(h["dengan_rag"]["jawaban"])] for h in HASIL],
      [14, 17, 34.5, 34.5])


def sumber(daftar_sumber):
    g = {}
    for s in daftar_sumber:
        m = re.match(r"Dokumen (\d).*hlm\. (\d+)", s)
        if m:
            g.setdefault(m.group(1), set()).add(int(m.group(2)))
    return "; ".join(f"Dokumen {k} (hlm. {', '.join(map(str, sorted(v)))})" for k, v in sorted(g.items())) or "–"


judul(2, "4.2", "Skor Fakta Kunci dan Sumber")
par("Skor fakta kunci setiap pertanyaan, fakta yang tidak muncul pada jawaban tanpa RAG, dan dokumen yang diambil "
    "oleh RAG ditunjukkan pada Tabel 4.2.")
rows = [[str(h["no"]), f"{koma(h['tanpa_rag']['skor_fakta'])}%", f"{koma(h['dengan_rag']['skor_fakta'])}%",
         ilmiah(e("; ".join(h["tanpa_rag"]["fakta_tidak_ada"]) or "–")), sumber(h["dengan_rag"]["sumber"])]
        for h in HASIL]
rows.append(["Rata-rata", f"{koma(r1)}%", f"{koma(r2)}%", "", ""])
tabel("4.2", "Skor fakta kunci, fakta yang tidak muncul tanpa RAG, dan sumber yang diambil RAG",
      ["No.", "Tanpa RAG", "Dengan RAG", "Fakta yang Tidak Muncul (Tanpa RAG)", "Sumber yang Diambil RAG"],
      rows, [12, 13, 14, 31, 30])
judul(2, "4.3", "Perbandingan Percobaan 1 dan Percobaan 2")
par("Tabel 4.3 membandingkan skor fakta kunci pada percobaan 1 yang memakai " + i("vector search") + " dan "
    "percobaan 2 yang memakai " + i("hybrid search") + ". Kedua percobaan dinilai dengan aturan yang sama.")
rows = [[str(b["no"]), f"{koma(a['tanpa_rag']['skor_fakta'])}%", f"{koma(a['dengan_rag']['skor_fakta'])}%",
         f"{koma(b['tanpa_rag']['skor_fakta'])}%", f"{koma(b['dengan_rag']['skor_fakta'])}%"]
        for a, b in zip(P1["hasil"], HASIL)]
rows.append(["Rata-rata", f"{koma(P1['meta']['rata_skor_tanpa_rag'])}%", f"{koma(p1b)}%", f"{koma(r1)}%",
             f"{koma(r2)}%"])
tabel("4.3", "Skor fakta kunci pada percobaan 1 dan percobaan 2",
      ["No.", "Percobaan 1 Tanpa RAG", "Percobaan 1 RAG (" + i("vector") + ")", "Percobaan 2 Tanpa RAG",
       "Percobaan 2 RAG (" + i("hybrid") + ")"], rows, [16, 21, 21, 21, 21])

judul(2, "4.4", "Pembahasan")
judul(3, "4.4.1", "Gambaran Umum")
par(f"Pada percobaan 2, rata-rata skor fakta kunci naik dari {koma(r1)}% tanpa RAG menjadi {koma(r2)}% dengan RAG. "
    f"RAG lebih unggul pada {ANGKA[menang]} dari {ANGKA[n]} pertanyaan dan sama baiknya pada {ANGKA[seri]} "
    "pertanyaan lainnya. Tidak ada pertanyaan yang skornya turun setelah memakai RAG. Selain lebih lengkap, setiap "
    "jawaban RAG juga menuliskan sumber dokumen sehingga mudah diperiksa.", 3)
judul(3, "4.4.2", "Pengetahuan Umum (Pertanyaan 1 dan 2)")
par("Pertanyaan 1 dan 2 membahas materi yang umum terdapat di buku teks, yaitu radius Schwarzschild sekitar 2,95 km, "
    "letak bola foton dan ISCO, serta suhu Hawking sekitar 6,17 × 10<sup>-8</sup> K. Pada kedua pertanyaan ini, model "
    "tanpa RAG sudah menjawab dengan benar dan memperoleh skor 100%. Hal ini menunjukkan bahwa materi tersebut sudah "
    "dipelajari model saat pelatihan.", 3)
par("Meskipun skornya sama, jawaban RAG lebih rinci. Contohnya, RAG menuliskan rumus T<sub>H</sub> = "
    "ħc<sup>3</sup>/(8πGMk<sub>B</sub>) dan menyebutkan bahwa suhu lubang hitam baru menyamai suhu radiasi latar "
    "belakang gelombang mikro kosmik (CMB) jika massanya sekitar 4,5 × 10<sup>22</sup> kg (Hawking, 1974).", 3)
judul(3, "4.4.3", "Data Numerik yang Rinci (Pertanyaan 3 dan 6)")
par("Tanpa RAG, model masih mengingat sebagian besar data GW150914, tetapi tidak menyebutkan massa lubang hitam akhir "
    "(62 M☉) dan Hadiah Nobel Fisika 2017 (Abbott dkk., 2016). Pada pertanyaan tentang M87* dan Sgr A*, model tanpa "
    "RAG tidak menyebutkan tanggal rilis, jarak, dan diameter cincin. Model juga menyebut ukuran bayangan Sgr A* "
    "sekitar 20 miliar km. Angka ini tidak sesuai dengan dokumen, karena radius Schwarzschild Sgr A* hanya sekitar "
    "12,7 juta km.", 3)
par("Dengan RAG, data tersebut muncul lengkap, bahkan jawaban pertanyaan 6 disajikan dalam bentuk tabel (Event "
    "Horizon Telescope Collaboration, 2019). Meskipun demikian, RAG masih melewatkan satu fakta pada masing-masing "
    "pertanyaan, yaitu Nobel 2017 pada pertanyaan 3 dan panjang gelombang EHT 1,3 mm pada pertanyaan 6. Artinya, "
    "model tidak selalu memakai seluruh isi konteks yang diberikan.", 3)
judul(3, "4.4.4", "Informasi Terbaru dan Halusinasi (Pertanyaan 4 dan 5)")
par("Perbedaan terbesar terlihat pada penemuan tahun 2024–2025. Tanpa RAG, model hanya memberi penjelasan umum "
    "tentang GW231123 dan GW250114 tanpa angka apa pun sehingga skornya 20%. Pada pertanyaan Gaia BH3, model tanpa RAG "
    "mengalami halusinasi. Model menyebut Gaia BH3 berada di rasi Sagittarius pada jarak 7.500 tahun cahaya dan "
    "merupakan sistem lubang hitam terdekat. Menurut dokumen, Gaia BH3 berada di rasi Aquila pada jarak sekitar 1.926 "
    "tahun cahaya, sedangkan lubang hitam terdekat adalah Gaia BH1 (Gaia Collaboration, 2024).", 3)
par("Dengan RAG, kedua pertanyaan dijawab dengan benar dan lengkap sehingga skornya 100%. Jawaban RAG juga "
    "menyebutkan bahwa luas horizon GW250114 naik dari sekitar 240.000 km<sup>2</sup> menjadi 400.000 km<sup>2</sup>. "
    "Data ini menjadi bukti teorema luas Hawking.", 3)
judul(3, "4.4.5", "Pengaruh Jenis Pencarian (Percobaan 1 dan 2)")
par(f"Pada percobaan 1 yang memakai {i('vector search')}, rata-rata skor RAG adalah {koma(p1b)}%. RAG gagal "
    "menjawab pertanyaan Gaia BH3 dan mendapat skor 0% karena potongan dokumen tentang Gaia BH3 tidak ikut terambil. "
    f"Nama khusus seperti Gaia BH3 kurang terwakili oleh {i('embedding')} yang berfokus pada makna kalimat. Pada "
    "kondisi ini, model menjawab dengan jujur bahwa informasinya tidak ditemukan dan tidak mengarang jawaban, sesuai "
    "dengan instruksi yang diberikan.", 3)
par(f"Setelah jenis pencarian diganti menjadi {i('hybrid search')} pada percobaan 2, potongan dokumen tentang Gaia "
    f"BH3 berada di urutan pertama hasil pencarian. Skor rata-rata RAG pun naik menjadi {koma(r2)}%. Hasil ini "
    f"menunjukkan bahwa kualitas RAG sangat bergantung pada tahap {i('retrieval')}.", 3)
judul(3, "4.4.6", "Waktu Respons dan Keterbatasan")
par(f"Rata-rata waktu respons tanpa RAG sekitar {w1} detik, sedangkan dengan RAG sekitar {w2} detik. RAG lebih "
    "lambat karena harus melakukan pencarian terlebih dahulu dan konteks yang dikirim ke model lebih panjang.", 3)
par("Skor fakta kunci juga memiliki keterbatasan. Skor ini hanya memeriksa apakah fakta yang diharapkan muncul, "
    "tetapi tidak mengurangi nilai jika jawaban memuat fakta yang salah. Oleh karena itu, pemeriksaan manual seperti "
    "pada subbab 4.4.3 dan 4.4.4 tetap diperlukan. Selain itu, kebenaran jawaban RAG bergantung pada kebenaran isi "
    f"dokumen {i('knowledge')}.", 3)

# ------------------------------------------------------------------ 5
judul(1, "5.", "KESIMPULAN")
par("Berdasarkan hasil percobaan, dapat disimpulkan bahwa:", 1)
daftar([
    f"RAG meningkatkan ketepatan dan kelengkapan jawaban model yang sama (Qwen3.8 27B). Rata-rata skor fakta kunci "
    f"naik dari {koma(r1)}% tanpa RAG menjadi {koma(r2)}% dengan RAG.",
    "Manfaat RAG paling besar terlihat pada informasi yang spesifik dan terbaru, seperti GW231123, GW250114, dan Gaia "
    "BH3. Tanpa RAG, model memberi jawaban umum atau berhalusinasi, sedangkan dengan RAG jawabannya sesuai dokumen.",
    "Untuk pengetahuan umum seperti radius Schwarzschild dan suhu Hawking, kedua kondisi sama-sama benar, tetapi RAG "
    "memberi detail yang lebih lengkap dan menyertakan sumber.",
    f"Kualitas tahap {i('retrieval')} sangat menentukan. {i('Hybrid search')} memperbaiki kegagalan "
    f"{i('vector search')} pada nama khusus sehingga skor RAG naik dari {koma(p1b)}% menjadi {koma(r2)}%.",
    "RAG menambah waktu respons dan bergantung pada kebenaran dokumen, tetapi tidak memerlukan pelatihan ulang sehingga "
    "efektif untuk menambah pengetahuan baru pada LLM.",
], 1)

# ------------------------------------------------------------------ 6
judul(1, "6.", "LAMPIRAN REPOSITORI")
par("Seluruh kode, file " + i("knowledge") + ", dan hasil percobaan dapat diakses melalui tautan dan file berikut.", 1)
daftar([
    f'Repositori GitHub: <a href="{URL_GITHUB}">{URL_GITHUB}</a>',
    "File ZIP: Tugas6_LLM-RAG_KhairaZahra_140310240007.zip (isi sama dengan repositori GitHub, tanpa file .env dan "
    "basis data lokal).",
    i("Knowledge") + " PDF: data/Knowledge_Lubang_Hitam.pdf (satu PDF gabungan dari tiga file pada folder "
    "data/sumber/).",
    "Hasil lengkap: hasil/hasil_perbandingan.md, .csv, dan .json.",
], 1)

# ------------------------------------------------------------------ DAFTAR PUSTAKA
H.append(f'<p style="{BASE}font-weight:bold;line-height:1.5;text-align:center;margin:0 0 12pt 0;">DAFTAR PUSTAKA</p>')
for ref in [
    "Abbott, B.P. dkk. 2016. ‘Observation of Gravitational Waves from a Binary Black Hole Merger’, "
    "<i>Physical Review Letters</i>, 116, 061102.",
    "Adhiar. 2026. <i>Machine-Learning-101: Modul-6-LLM+Agno</i> [Repositori GitHub]. Tersedia di: "
    "https://github.com/adhiar/Machine-Learning-101.",
    "Agno. 2026. <i>Agno Documentation: Knowledge and Agentic RAG</i>. Tersedia di: https://docs.agno.com.",
    "Event Horizon Telescope Collaboration. 2019. ‘First M87 Event Horizon Telescope Results. I. The Shadow of the "
    "Supermassive Black Hole’, <i>The Astrophysical Journal Letters</i>, 875, L1.",
    "Gaia Collaboration, Panuzzo, P. dkk. 2024. ‘Discovery of a dormant 33 solar-mass black hole in pre-release Gaia "
    "astrometry’, <i>Astronomy &amp; Astrophysics</i>, 686, L2.",
    "Groq. 2026. <i>GroqCloud Documentation</i>. Tersedia di: https://console.groq.com/docs.",
    "Hawking, S.W. 1974. ‘Black hole explosions?’, <i>Nature</i>, 248, pp. 30–31.",
    "Ji, Z., Lee, N., Frieske, R. dkk. 2023. ‘Survey of Hallucination in Natural Language Generation’, "
    "<i>ACM Computing Surveys</i>, 55(12), pp. 1–38.",
    "LanceDB. 2026. <i>LanceDB Documentation</i>. Tersedia di: https://lancedb.github.io/lancedb/.",
    "Lewis, P., Perez, E., Piktus, A. dkk. 2020. ‘Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks’, "
    "<i>Advances in Neural Information Processing Systems</i>, 33, pp. 9459–9474.",
    "Reimers, N. dan Gurevych, I. 2019. ‘Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks’, "
    "<i>Proceedings of EMNLP-IJCNLP</i>, pp. 3982–3992.",
    "Vaswani, A., Shazeer, N., Parmar, N. dkk. 2017. ‘Attention Is All You Need’, <i>Advances in Neural Information "
    "Processing Systems</i>, 30, pp. 5998–6008.",
]:
    H.append(f'<p style="{BASE}{JUSTIFY}margin:0 0 4pt 0;text-indent:-{CM}pt;">{ref}</p>')

out = ROOT / "hasil" / "laporan.html"
out.write_text('<meta charset="utf-8">' + "\n".join(H), encoding="utf-8")
print("OK", out.relative_to(ROOT), len(out.read_text(encoding="utf-8")), "karakter")
