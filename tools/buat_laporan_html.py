# -*- coding: utf-8 -*-
"""
Menyusun isi laporan (HTML) dari hasil/hasil_perbandingan.json.
HTML ini ditempel ke Google Docs laporan dan juga disimpan sebagai arsip.

Penulis: Khaira Zahra Firmansyah (140310240007)
Jalankan: python tools/buat_laporan_html.py [URL_GITHUB]
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "hasil" / "hasil_perbandingan.json").read_text(encoding="utf-8"))
META, HASIL = DATA["meta"], DATA["hasil"]
P1 = json.loads((ROOT / "hasil" / "percobaan1_vector_search" / "hasil_perbandingan.json").read_text(encoding="utf-8"))
URL_GITHUB = sys.argv[1] if len(sys.argv) > 1 else "(tautan GitHub)"
NAMA_ZIP = "Tugas6_LLM-RAG_KhairaZahra_140310240007.zip"

F = "font-family:'Times New Roman';"
P = f"{F}font-size:12pt;line-height:1.5;text-align:justify;margin:0 0 6pt 0;"
H1 = f"{F}font-size:12pt;font-weight:bold;margin:12pt 0 6pt 0;"
H2 = f"{F}font-size:12pt;font-weight:bold;margin:8pt 0 4pt 0;"
TD = f"{F}font-size:10pt;line-height:1.15;border:1px solid #000;padding:4pt;vertical-align:top;"
TH = TD + "background:#D9E2F3;font-weight:bold;text-align:center;vertical-align:middle;"


def e(t):
    return html.escape(t, quote=False)


def ilmiah(t):
    """Rapikan notasi: 10^-8 -> superscript, r_s -> subscript, M_sun -> M☉."""
    t = re.sub(r"\^\s*\{?(-?[\d.,]+)\}?", r"<sup>\1</sup>", t)
    t = t.replace("M_sun", "M☉").replace("M\\_sun", "M☉").replace("M_\\odot", "M☉")
    t = re.sub(r"\b([rTSMt])_(s|H|BH|evap|P|B)\b", r"\1<sub>\2</sub>", t)
    return t


def md_ke_html(md):
    """Konversi Markdown sederhana jawaban model -> HTML untuk sel tabel."""
    out = []
    for baris in md.strip().splitlines():
        b = baris.strip()
        if not b or set(b) <= {"-", "|", ":", " "}:
            continue
        b = re.sub(r"^#{1,6}\s*", "", b)
        b = e(b)
        b = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", b)
        b = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<i>\1</i>", b)
        b = re.sub(r"`(.+?)`", r"\1", b)
        b = ilmiah(b)
        if b.startswith("|"):  # tabel markdown di dalam jawaban -> baris teks
            b = " ; ".join(c.strip() for c in b.strip("|").split("|"))
        b = re.sub(r"^[-*•]\s+", "• ", b)
        out.append(b)
    return "<br>".join(out)


def p(t):
    return f'<p style="{P}">{t}</p>'


def tabel(header, rows, lebar):
    s = f'<table style="border-collapse:collapse;width:100%;">'
    s += "<tr>" + "".join(f'<td style="{TH}width:{w}%;">{h}</td>' for h, w in zip(header, lebar)) + "</tr>"
    for r in rows:
        s += "<tr>" + "".join(f'<td style="{TD}width:{w}%;">{c}</td>' for c, w in zip(r, lebar)) + "</tr>"
    return s + "</table>"


def daftar(items, nomor=True):
    tag = "ol" if nomor else "ul"
    return (f'<{tag} style="margin:0 0 6pt 0;">' +
            "".join(f'<li style="{P}margin:0 0 3pt 0;">{i}</li>' for i in items) + f"</{tag}>")


r1, r2 = META["rata_skor_tanpa_rag"], META["rata_skor_dengan_rag"]
koma = lambda x: f"{x:g}".replace(".", ",")  # noqa: E731  (format angka Indonesia)
n = len(HASIL)
menang = sum(h["dengan_rag"]["skor_fakta"] > h["tanpa_rag"]["skor_fakta"] for h in HASIL)
seri = sum(h["dengan_rag"]["skor_fakta"] == h["tanpa_rag"]["skor_fakta"] for h in HASIL)
w1 = sum(h["tanpa_rag"]["waktu_s"] for h in HASIL) / n
w2 = sum(h["dengan_rag"]["waktu_s"] for h in HASIL) / n

H = []
H.append(f'<p style="{F}font-size:14pt;font-weight:bold;text-align:center;margin:0 0 4pt 0;">'
         "Perbandingan Hasil Generatif Large Language Model Tanpa dan Dengan "
         "Retrieval-Augmented Generation (RAG) pada Topik Lubang Hitam</p>")
H.append(f'<p style="{F}font-size:12pt;font-weight:bold;text-align:center;margin:0 0 2pt 0;">'
         "Khaira Zahra Firmansyah (140310240007)</p>")
H.append(f'<p style="{F}font-size:12pt;text-align:center;margin:0 0 2pt 0;">'
         "Laporan Tugas 6 – LLM dengan RAG, Mata Kuliah Machine Learning</p>")
H.append(f'<p style="{F}font-size:12pt;text-align:center;margin:0 0 12pt 0;">'
         "Program Studi Fisika, Fakultas Matematika dan Ilmu Pengetahuan Alam, Universitas Padjadjaran</p>")

# 1. PENDAHULUAN
H.append(f'<p style="{H1}">1.&nbsp;&nbsp;PENDAHULUAN</p>')
H.append(f'<p style="{H2}">1.1&nbsp;&nbsp;Latar Belakang</p>')
H.append(p("<i>Large Language Model</i> (LLM) adalah model kecerdasan buatan yang dilatih dengan data teks dalam jumlah "
           "sangat besar sehingga mampu memahami pertanyaan dan menyusun jawaban dalam bahasa manusia. Namun, pengetahuan "
           "LLM terbatas pada data saat pelatihan. Akibatnya, LLM dapat memberikan jawaban yang kurang spesifik, kurang "
           "mutakhir, atau bahkan keliru (halusinasi) ketika ditanya informasi yang sangat detail atau terbaru."))
H.append(p("<i>Retrieval-Augmented Generation</i> (RAG) adalah teknik yang menggabungkan pencarian informasi eksternal "
           "dengan kemampuan generatif LLM. Dokumen pengetahuan diubah menjadi vektor (<i>embedding</i>), lalu bagian "
           "dokumen yang paling mirip maknanya dengan pertanyaan pengguna diambil dan diberikan kepada LLM sebagai "
           "konteks. Dengan cara ini, LLM dapat menjawab berdasarkan sumber yang jelas tanpa perlu dilatih ulang."))
H.append(p("Pada tugas ini dipilih topik yang seragam dan spesifik, yaitu <b>Lubang Hitam: Teori dan Pengamatan</b>. "
           "Topik ini sesuai dengan bidang Fisika serta memuat banyak nilai numerik dan penemuan terbaru (tahun 2024–2025) "
           "sehingga cocok untuk menguji ketepatan jawaban LLM."))
H.append(f'<p style="{H2}">1.2&nbsp;&nbsp;Tujuan</p>')
H.append(daftar([
    "Membangun sistem RAG menggunakan Agno, Groq, LanceDB, dan SentenceTransformer berdasarkan repositori praktikum.",
    "Menyusun knowledge berupa 1 PDF gabungan dari 3 file pengetahuan tentang lubang hitam.",
    f"Membandingkan hasil generatif model yang sama (<b>{e(META['model'])}</b>) tanpa RAG dan dengan RAG.",
    "Membuat fitur tambahan berupa perbandingan otomatis dengan skor fakta kunci dan kutipan sumber.",
]))

# 2. DASAR TEORI
H.append(f'<p style="{H1}">2.&nbsp;&nbsp;DASAR TEORI</p>')
H.append(f'<p style="{H2}">2.1&nbsp;&nbsp;Large Language Model (LLM)</p>')
H.append(p("LLM bekerja dengan memprediksi token (potongan kata) berikutnya berdasarkan token-token sebelumnya. Model yang "
           f"digunakan adalah <b>{e(META['model'])}</b>, yaitu model Qwen3.8 dengan 27 miliar parameter yang diakses melalui "
           "layanan Groq. Satu model yang sama digunakan pada kedua kondisi agar perbandingannya adil."))
H.append(f'<p style="{H2}">2.2&nbsp;&nbsp;Retrieval-Augmented Generation (RAG)</p>')
H.append(p("RAG terdiri atas dua tahap utama. Tahap <b>retrieval</b> mencari potongan dokumen yang relevan, sedangkan tahap "
           "<b>generation</b> menyusun jawaban menggunakan potongan dokumen tersebut. Secara sederhana, RAG membuat LLM "
           "seperti mahasiswa yang mengerjakan ujian <i>open book</i>: sebelum menjawab, ia membuka buku catatan terlebih dahulu."))
H.append(f'<p style="{H2}">2.3&nbsp;&nbsp;Embedding dan Vector Database</p>')
H.append(p("<i>Embedding</i> adalah representasi teks dalam bentuk vektor angka. Teks yang maknanya mirip akan memiliki vektor "
           f"yang berdekatan. Pada tugas ini digunakan model <b>{e(META['embedder'].split('/')[-1])}</b> yang menghasilkan "
           "vektor 384 dimensi dan mendukung Bahasa Indonesia. Vektor disimpan di <b>LanceDB</b>, yaitu basis data vektor lokal."))
H.append(p("Pencarian dapat dilakukan dengan tiga cara: <b>vector search</b> (mencari kemiripan makna), <b>keyword/full-text "
           "search</b> (mencari kecocokan kata), dan <b>hybrid search</b> (gabungan keduanya). Hybrid search unggul untuk "
           "pertanyaan yang memuat nama khusus atau kode, misalnya \"Gaia BH3\" atau \"GW250114\", karena kata tersebut "
           f"dapat dicocokkan secara langsung. Pada setiap pencarian diambil {META['top_k']} potongan teratas."))
H.append(f'<p style="{H2}">2.4&nbsp;&nbsp;Agno dan Groq</p>')
H.append(p("<b>Agno</b> adalah <i>framework</i> Python untuk membuat agent LLM. Dengan pengaturan "
           "<i>search_knowledge=True</i>, agent dapat memanggil alat pencarian knowledge secara mandiri sebelum menjawab "
           "(<i>agentic RAG</i>). <b>Groq</b> adalah penyedia layanan inferensi LLM berkecepatan tinggi yang diakses "
           "menggunakan API key yang disimpan di file <i>.env</i>."))

# 3. METODOLOGI
H.append(f'<p style="{H1}">3.&nbsp;&nbsp;METODOLOGI</p>')
H.append(f'<p style="{H2}">3.1&nbsp;&nbsp;Alat dan Bahan</p>')
H.append(tabel(["Komponen", "Keterangan"], [
    ["Bahasa pemrograman", "Python 3.12 dalam virtual environment (.venv)"],
    ["Framework agent", "Agno 3.x"],
    ["LLM", f"{e(META['model'])} melalui Groq API (temperature 0,2; maksimal 480 token keluaran)"],
    ["Model embedding", f"{e(META['embedder'])} (384 dimensi)"],
    ["Vector database", "LanceDB lokal (folder token/lancedb, tabel lubang_hitam)"],
    ["Jenis pencarian", "Percobaan 1: vector search; Percobaan 2 (hasil akhir): hybrid search (vektor + kata kunci)"],
    ["Knowledge", "1 PDF gabungan (Knowledge_Lubang_Hitam.pdf) dari 3 file PDF"],
    ["Repositori acuan", "adhiar/Machine-Learning-101 – Modul-6-LLM+Agno"],
], [30, 70]))
H.append(p(""))
H.append(f'<p style="{H2}">3.2&nbsp;&nbsp;Knowledge: 3 File Menjadi 1 PDF</p>')
H.append(tabel(["No", "Nama File", "Isi Pokok"], [
    ["1", "Dokumen 1 – Dasar Teori Lubang Hitam",
     "Relativitas Umum, radius Schwarzschild (r<sub>s</sub> = 2GM/c<sup>2</sup>), bola foton, ISCO, dilatasi waktu, "
     "teorema tanpa rambut, dan klasifikasi lubang hitam."],
    ["2", "Dokumen 2 – Termodinamika dan Radiasi Hawking",
     "Teorema luas Hawking, entropi Bekenstein–Hawking, empat hukum mekanika lubang hitam, suhu Hawking, "
     "penguapan, dan paradoks informasi."],
    ["3", "Dokumen 3 – Pengamatan Lubang Hitam",
     "LIGO–Virgo–KAGRA, GW150914, GW190521, GW231123, GW250114, Event Horizon Telescope (M87* dan Sgr A*), "
     "serta Gaia BH1 dan Gaia BH3."],
], [7, 33, 60]))
H.append(p("Ketiga file disatukan menjadi satu PDF (10 halaman, termasuk sampul). Setiap halaman diberi <i>footer</i> "
           "berisi nama dokumen sehingga setiap potongan teks di database tetap membawa identitas sumbernya."))
H.append(f'<p style="{H2}">3.3&nbsp;&nbsp;Langkah Kerja</p>')
H.append(daftar([
    "Meng-<i>clone</i> repositori praktikum, membuat virtual environment, dan memasang paket dari requirements.txt.",
    "Membuat file <i>.env</i> berisi GROQ_API_KEY dari console.groq.com (file ini tidak diunggah ke GitHub).",
    "Menyusun 3 file PDF pengetahuan dan menggabungkannya menjadi 1 PDF (tools/buat_pdf_knowledge.py).",
    "<b>Indexing</b> (2_buat_knowledge_rag.py): PDF dibaca per halaman, dipotong menjadi <i>chunk</i>, diubah menjadi "
    "embedding, lalu disimpan ke LanceDB.",
    "<b>Tanpa RAG</b> (1_llm_tanpa_rag.py): pertanyaan langsung dikirim ke LLM.",
    "<b>Dengan RAG</b> (3_llm_dengan_rag.py): agent mencari 5 <i>chunk</i> paling relevan di LanceDB, lalu LLM menjawab "
    "berdasarkan konteks tersebut dan menyebutkan sumbernya.",
    f"<b>Percobaan 1:</b> menjalankan {n} pertanyaan uji pada kedua kondisi secara otomatis (4_bandingkan_rag.py) "
    "dengan vector search.",
    "Menganalisis kegagalan percobaan 1, lalu mengganti jenis pencarian menjadi hybrid search dan merapikan notasi "
    "LaTeX pada jawaban model.",
    f"<b>Percobaan 2:</b> mengulang {n} pertanyaan uji dengan hybrid search. Agent dibatasi satu kali pencarian per "
    "pertanyaan agar permintaan tidak melebihi batas akun Groq gratis (7.000 token masukan dan 1.000 token keluaran per "
    "menit). Kedua percobaan dinilai dengan aturan yang sama (tools/skor_ulang.py).",
]))
H.append(f'<p style="{H2}">3.4&nbsp;&nbsp;Fitur Tambahan: Perbandingan Otomatis dan Skor Fakta Kunci</p>')
H.append(p("Agar perbandingan tidak hanya berdasarkan penilaian subjektif, dibuat fitur tambahan dengan algoritma berikut:"))
H.append(daftar([
    "Baca setiap pertanyaan, ekspektasi user, dan daftar <b>fakta kunci</b> dari file pertanyaan.json.",
    "Kirim pertanyaan ke agent tanpa RAG dan agent dengan RAG. Keduanya dibuat baru untuk setiap pertanyaan sehingga "
    "tidak ada memori percakapan, dan memakai model, <i>temperature</i>, serta batas token yang sama.",
    "Untuk setiap jawaban, periksa apakah setiap fakta kunci muncul menggunakan pola teks (<i>regular expression</i>).",
    "Hitung <b>Skor Fakta = (jumlah fakta kunci yang muncul ÷ jumlah seluruh fakta kunci) × 100%</b>.",
    "Catat waktu respons serta dokumen dan halaman yang diambil oleh RAG sebagai <b>kutipan sumber</b>.",
    "Simpan hasil ke hasil/hasil_perbandingan.json, .csv, dan .md, lalu hitung skor rata-rata.",
]))

# 4. HASIL DAN PEMBAHASAN
H.append(f'<p style="{H1}">4.&nbsp;&nbsp;HASIL DAN PEMBAHASAN</p>')
H.append(f'<p style="{H2}">4.1&nbsp;&nbsp;Tabel Perbandingan Jawaban</p>')
H.append(p(f"Tabel 1 memuat jawaban asli model pada percobaan 2 (diuji pada {e(META['waktu_uji'])} WIB) untuk {n} pertanyaan. Kolom "
           "Qwen3.8:27B adalah jawaban tanpa RAG, sedangkan kolom Qwen3.8:27B + RAG adalah jawaban dengan RAG."))
rows = []
for h in HASIL:
    rows.append([f"<b>{h['no']}.</b> {e(h['pertanyaan'])}", ilmiah(e(h["ekspektasi"])),
                 md_ke_html(h["tanpa_rag"]["jawaban"]), md_ke_html(h["dengan_rag"]["jawaban"])])
H.append(f'<p style="{F}font-size:11pt;font-weight:bold;text-align:center;margin:6pt 0 4pt 0;">'
         "Tabel 1. Perbandingan jawaban LLM tanpa RAG dan dengan RAG</p>")
H.append(tabel(["Prompt/Pertanyaan", "Ekspektasi User", "Qwen3.8:27B", "Qwen3.8:27B + RAG"], rows, [17, 21, 31, 31]))
H.append(p(""))

H.append(f'<p style="{H2}">4.2&nbsp;&nbsp;Skor Fakta Kunci dan Sumber</p>')
rows = []
for h in HASIL:
    rows.append([str(h["no"]), f"{koma(h['tanpa_rag']['skor_fakta'])}%", f"{koma(h['dengan_rag']['skor_fakta'])}%",
                 e(", ".join(h["tanpa_rag"]["fakta_tidak_ada"]) or "–"),
                 e("; ".join(h["dengan_rag"]["sumber"]) or "–")])
rows.append(["<b>Rata-rata</b>", f"<b>{koma(r1)}%</b>", f"<b>{koma(r2)}%</b>", "", ""])
H.append(f'<p style="{F}font-size:11pt;font-weight:bold;text-align:center;margin:6pt 0 4pt 0;">'
         "Tabel 2. Skor fakta kunci, fakta yang terlewat tanpa RAG, dan sumber yang diambil RAG</p>")
H.append(tabel(["No", "Tanpa RAG", "Dengan RAG", "Fakta yang terlewat (tanpa RAG)", "Sumber RAG (dokumen, halaman)"],
               rows, [8, 12, 12, 34, 34]))
H.append(p(""))

H.append(f'<p style="{H2}">4.3&nbsp;&nbsp;Perbandingan Percobaan 1 (Vector Search) dan Percobaan 2 (Hybrid Search)</p>')
H.append(p("Tabel 1 dan Tabel 2 di atas adalah hasil percobaan 2 (hasil akhir). Tabel 3 membandingkan skor fakta kunci "
           "pada kedua percobaan. Kedua percobaan dinilai dengan aturan yang sama."))
rows = []
for a, b in zip(P1["hasil"], HASIL):
    rows.append([str(b["no"]), f"{koma(a['tanpa_rag']['skor_fakta'])}%", f"{koma(a['dengan_rag']['skor_fakta'])}%",
                 f"{koma(b['tanpa_rag']['skor_fakta'])}%", f"{koma(b['dengan_rag']['skor_fakta'])}%"])
rows.append(["<b>Rata-rata</b>", f"<b>{koma(P1['meta']['rata_skor_tanpa_rag'])}%</b>",
             f"<b>{koma(P1['meta']['rata_skor_dengan_rag'])}%</b>", f"<b>{koma(r1)}%</b>", f"<b>{koma(r2)}%</b>"])
H.append(f'<p style="{F}font-size:11pt;font-weight:bold;text-align:center;margin:6pt 0 4pt 0;">'
         "Tabel 3. Skor fakta kunci pada percobaan 1 dan percobaan 2</p>")
H.append(tabel(["No", "P1 Tanpa RAG", "P1 Dengan RAG (vector)", "P2 Tanpa RAG", "P2 Dengan RAG (hybrid)"],
               rows, [12, 22, 22, 22, 22]))
H.append(p(""))

H.append(f'<p style="{H2}">4.4&nbsp;&nbsp;Pembahasan</p>')
p1a, p1b = P1["meta"]["rata_skor_tanpa_rag"], P1["meta"]["rata_skor_dengan_rag"]
H.append(p(f"<b>a. Gambaran umum.</b> Pada percobaan 2 (hasil akhir), rata-rata skor fakta kunci naik dari "
           f"<b>{koma(r1)}%</b> tanpa RAG menjadi <b>{koma(r2)}%</b> dengan RAG. RAG unggul pada {menang} dari {n} "
           f"pertanyaan dan sama baiknya pada {seri} pertanyaan; tidak ada pertanyaan yang skornya turun. Selain lebih "
           "lengkap, jawaban dengan RAG juga selalu mencantumkan sumber dokumen sehingga mudah diperiksa kebenarannya."))
H.append(p("<b>b. Pengetahuan umum (pertanyaan 1 dan 2).</b> Untuk materi yang sudah banyak dibahas di buku teks, "
           "seperti radius Schwarzschild (sekitar 2,95 km), bola foton, ISCO, dan suhu Hawking (sekitar 6,17 × 10<sup>-8</sup> K), "
           "model tanpa RAG sudah menjawab dengan benar (skor 100%). Artinya, model Qwen3.8 27B sudah mempelajari materi "
           "ini saat pelatihan. Meskipun demikian, RAG tetap menambah detail yang sesuai dokumen, misalnya rumus "
           "T<sub>H</sub> = ħc<sup>3</sup>/(8πGMk<sub>B</sub>), suhu dalam satuan nanokelvin, serta massa sekitar "
           "4,5 × 10<sup>22</sup> kg saat suhu lubang hitam sama dengan suhu CMB."))
H.append(p("<b>c. Data numerik yang rinci (pertanyaan 3 dan 6).</b> Tanpa RAG, model mengingat sebagian besar data "
           "GW150914, tetapi melewatkan massa akhir (62 M☉) dan tidak menyebut Nobel 2017. Pada perbandingan M87* dan "
           "Sgr A*, model tanpa RAG tidak menyebut tanggal rilis, jarak, dan diameter cincin dalam mikrodetik busur, "
           "serta menyebut ukuran bayangan Sgr A* sekitar 20 miliar km. Angka ini tidak sesuai dengan dokumen, karena "
           "radius Schwarzschild Sgr A* hanya sekitar 12,7 juta km. Dengan RAG, data tersebut muncul lengkap dan rapi "
           "(pertanyaan 6 bahkan disajikan dalam tabel). Fakta yang masih terlewat oleh RAG adalah Nobel 2017 (pertanyaan 3) dan panjang gelombang EHT "
           "1,3 mm (pertanyaan 6), sehingga skornya 83,3%. Hal ini menunjukkan bahwa model tidak selalu memakai seluruh "
           "isi konteks yang diberikan."))
H.append(p("<b>d. Informasi terbaru dan halusinasi (pertanyaan 4 dan 5).</b> Perbedaan terbesar terjadi pada penemuan "
           "terbaru tahun 2024–2025. Tanpa RAG, model hanya memberi penjelasan umum tentang GW231123 dan GW250114 tanpa "
           "angka (skor 20%). Untuk Gaia BH3, model tanpa RAG bahkan <b>berhalusinasi</b>: menyebut lokasi di rasi "
           "Sagittarius dengan jarak 7.500 tahun cahaya dan menyebutnya sistem terdekat, padahal menurut dokumen Gaia BH3 "
           "berada di rasi Aquila, berjarak sekitar 1.926 tahun cahaya, dan yang terdekat adalah Gaia BH1. Dengan RAG, "
           "kedua pertanyaan dijawab dengan benar dan lengkap (skor 100%), termasuk luas horizon GW250114 yang naik dari "
           "sekitar 240.000 km<sup>2</sup> menjadi 400.000 km<sup>2</sup> sebagai bukti teorema luas Hawking."))
H.append(p(f"<b>e. Pengaruh jenis pencarian (percobaan 1 vs 2).</b> Pada percobaan 1 (vector search), skor rata-rata "
           f"RAG adalah {koma(p1b)}% dan RAG gagal menjawab pertanyaan Gaia BH3 (skor 0%). Potongan dokumen tentang Gaia "
           "BH3 tidak ikut terambil karena nama khusus seperti \"Gaia BH3\" kurang terwakili oleh embedding makna. "
           "Menariknya, model menjawab dengan jujur bahwa informasinya tidak ditemukan dan tidak mengarang jawaban, sesuai "
           "instruksi RAG. Setelah diganti menjadi hybrid search (makna + kata kunci) pada percobaan 2, potongan tersebut "
           f"berada di urutan pertama dan skor RAG naik menjadi {koma(r2)}%. Jadi, kualitas RAG sangat bergantung pada "
           "kualitas tahap retrieval."))
H.append(p(f"<b>f. Waktu respons dan keterbatasan.</b> Rata-rata waktu respons tanpa RAG sekitar {koma(round(w1, 1))} detik, "
           f"sedangkan dengan RAG sekitar {koma(round(w2, 1))} detik, karena RAG memerlukan tahap pencarian dan konteks yang lebih "
           "panjang. Skor fakta kunci juga memiliki keterbatasan: skor ini hanya memeriksa apakah fakta yang diharapkan "
           "muncul, tetapi tidak mengurangi nilai jika ada fakta yang salah. Oleh karena itu, pemeriksaan manual seperti "
           "pada poin c dan d tetap diperlukan. Selain itu, kebenaran jawaban RAG bergantung pada kebenaran isi dokumen "
           "knowledge."))

# 5. KESIMPULAN
H.append(f'<p style="{H1}">5.&nbsp;&nbsp;KESIMPULAN</p>')
H.append(p("Berdasarkan hasil percobaan, dapat disimpulkan bahwa:"))
H.append(daftar([
    f"RAG meningkatkan ketepatan dan kelengkapan jawaban model yang sama (Qwen3.8 27B). Rata-rata skor fakta kunci naik "
    f"dari {koma(r1)}% (tanpa RAG) menjadi {koma(r2)}% (dengan RAG).",
    "Manfaat RAG paling besar terlihat pada informasi yang spesifik dan terbaru (GW231123, GW250114, Gaia BH3). Tanpa "
    "RAG, model memberi jawaban umum atau bahkan berhalusinasi, sedangkan dengan RAG jawabannya sesuai dokumen.",
    "Untuk pengetahuan umum yang sudah dipelajari model (radius Schwarzschild dan suhu Hawking), kedua kondisi sama-sama "
    "benar, tetapi RAG memberi detail yang lebih lengkap beserta sumbernya.",
    f"Kualitas tahap retrieval sangat menentukan. Hybrid search (makna + kata kunci) memperbaiki kegagalan vector search "
    f"pada nama khusus, sehingga skor RAG naik dari {koma(p1b)}% menjadi {koma(r2)}%.",
    "RAG menambah waktu respons dan bergantung pada kebenaran dokumen, tetapi tidak memerlukan pelatihan ulang model, "
    "sehingga efektif untuk menambah pengetahuan baru pada LLM.",
]))

# 6. LAMPIRAN
H.append(f'<p style="{H1}">6.&nbsp;&nbsp;LAMPIRAN REPOSITORI</p>')
H.append(tabel(["Lampiran", "Keterangan"], [
    ["Repositori GitHub", f'<a href="{e(URL_GITHUB)}">{e(URL_GITHUB)}</a>'],
    ["File ZIP", f"{NAMA_ZIP} (isi sama dengan repositori GitHub, tanpa file .env dan database lokal)"],
    ["Knowledge PDF", "data/Knowledge_Lubang_Hitam.pdf (1 PDF gabungan dari 3 file pada folder data/sumber/)"],
    ["Hasil lengkap", "hasil/hasil_perbandingan.md, .csv, dan .json"],
], [30, 70]))

# DAFTAR PUSTAKA
H.append(f'<p style="{H1}">DAFTAR PUSTAKA</p>')
for ref in [
    "Lewis, P., Perez, E., Piktus, A., dkk. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. "
    "<i>Advances in Neural Information Processing Systems</i>, 33, 9459–9474.",
    "Reimers, N., &amp; Gurevych, I. (2019). Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. "
    "<i>Proceedings of EMNLP-IJCNLP</i>, 3982–3992.",
    "Adhiar. (2026). <i>Machine-Learning-101: Modul-6-LLM+Agno</i> [Repositori GitHub]. "
    "https://github.com/adhiar/Machine-Learning-101",
    "Agno. (2026). <i>Agno Documentation: Knowledge and Agentic RAG</i>. https://docs.agno.com",
    "Abbott, B. P., dkk. (LIGO Scientific Collaboration &amp; Virgo Collaboration). (2016). Observation of Gravitational "
    "Waves from a Binary Black Hole Merger. <i>Physical Review Letters</i>, 116, 061102.",
    "Event Horizon Telescope Collaboration. (2019). First M87 Event Horizon Telescope Results. I. The Shadow of the "
    "Supermassive Black Hole. <i>The Astrophysical Journal Letters</i>, 875, L1.",
    "Hawking, S. W. (1974). Black hole explosions? <i>Nature</i>, 248, 30–31.",
    "Gaia Collaboration, Panuzzo, P., dkk. (2024). Discovery of a dormant 33 solar-mass black hole in pre-release Gaia "
    "astrometry. <i>Astronomy &amp; Astrophysics</i>, 686, L2.",
]:
    H.append(f'<p style="{F}font-size:12pt;line-height:1.5;text-align:justify;margin:0 0 4pt 0;'
             f'padding-left:24pt;text-indent:-24pt;">{ref}</p>')

out = ROOT / "hasil" / "laporan.html"
out.write_text('<meta charset="utf-8">' + "\n".join(H), encoding="utf-8")
print("OK", out, len(out.read_text()), "karakter")
