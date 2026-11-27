# -*- coding: utf-8 -*-
"""
Isi teks tiga dokumen pengetahuan (knowledge) untuk RAG.
Topik seragam & spesifik: LUBANG HITAM (Black Hole) - teori dan pengamatan.

Disusun oleh: Khaira Zahra Firmansyah (140310240007)
Teks merupakan rangkuman yang ditulis ulang dari sumber-sumber yang dicantumkan
pada bagian "Referensi" di setiap dokumen.
"""

DOKUMEN = [
    # ------------------------------------------------------------------ 1
    {
        "file": "Dokumen_1_Dasar_Teori_Lubang_Hitam.pdf",
        "judul": "Dokumen 1 - Dasar Teori Lubang Hitam",
        "subjudul": "Relativitas Umum, Radius Schwarzschild, Klasifikasi, dan Struktur Lubang Hitam",
        "bagian": [
            ("1. Pengertian Lubang Hitam",
             [
                 "Lubang hitam adalah daerah ruang-waktu yang gravitasinya sangat kuat sehingga tidak ada partikel maupun "
                 "radiasi elektromagnetik, termasuk cahaya, yang dapat lolos dari dalamnya. Batas daerah tersebut disebut "
                 "horizon peristiwa (event horizon). Apa pun yang sudah melewati horizon peristiwa tidak dapat lagi "
                 "berkomunikasi dengan pengamat di luar.",
                 "Lubang hitam merupakan prediksi teori Relativitas Umum yang dipublikasikan Albert Einstein pada tahun 1915. "
                 "Dalam teori ini gravitasi bukan dipandang sebagai gaya biasa, melainkan sebagai kelengkungan ruang-waktu "
                 "yang ditimbulkan oleh massa dan energi. Istilah \"black hole\" dipopulerkan oleh fisikawan John Archibald "
                 "Wheeler pada tahun 1967.",
             ]),
            ("2. Solusi Schwarzschild dan Radius Schwarzschild",
             [
                 "Pada tahun 1916 Karl Schwarzschild menemukan solusi eksak pertama persamaan medan Einstein untuk benda "
                 "bermassa M yang bulat sempurna, tidak berotasi, dan tidak bermuatan. Solusi ini memuat jari-jari kritis "
                 "yang disebut radius Schwarzschild:",
                 "EQ: r_s = 2GM / c^2",
                 "dengan G = 6,674 x 10^-11 N m^2/kg^2 adalah konstanta gravitasi dan c = 2,998 x 10^8 m/s adalah kelajuan "
                 "cahaya. Radius Schwarzschild sebanding lurus dengan massa. Untuk massa Matahari (1 M_sun = 1,989 x 10^30 kg) "
                 "diperoleh r_s kira-kira 2,95 km, sedangkan untuk massa Bumi r_s hanya sekitar 8,87 mm. Artinya, Matahari "
                 "harus dimampatkan hingga berjari-jari sekitar 3 km agar menjadi lubang hitam.",
                 "Beberapa jari-jari penting di sekitar lubang hitam Schwarzschild adalah: (a) horizon peristiwa pada r = r_s; "
                 "(b) bola foton (photon sphere) pada r = 1,5 r_s = 3GM/c^2, tempat cahaya dapat mengorbit secara melingkar "
                 "namun tidak stabil; dan (c) orbit melingkar stabil terdalam (ISCO, innermost stable circular orbit) pada "
                 "r = 3 r_s = 6GM/c^2. Materi di dalam ISCO akan jatuh spiral dengan cepat ke dalam lubang hitam.",
             ]),
            ("3. Dilatasi Waktu Gravitasi dan Gaya Pasang Surut",
             [
                 "Di dekat lubang hitam, waktu berjalan lebih lambat bagi pengamat yang diam dibandingkan pengamat yang jauh. "
                 "Untuk lubang hitam Schwarzschild hubungannya adalah:",
                 "EQ: dtau = dt · sqrt(1 - r_s / r)",
                 "dengan dtau adalah waktu proper pengamat pada jarak r dan dt waktu pengamat di tempat sangat jauh. Ketika r "
                 "mendekati r_s, faktor akar mendekati nol sehingga bagi pengamat jauh benda yang jatuh tampak melambat dan "
                 "\"membeku\" di horizon, serta cahayanya mengalami pergeseran merah gravitasi yang makin besar.",
                 "Perbedaan tarikan gravitasi antara kaki dan kepala benda yang jatuh (gaya pasang surut) dapat meregangkan "
                 "benda secara memanjang dan menekannya ke samping. Efek ini dikenal sebagai spaghettification. Pada lubang "
                 "hitam bermassa bintang, efek ini sudah mematikan sebelum horizon, sedangkan pada lubang hitam supermasif "
                 "gaya pasang surut di horizon justru relatif lemah karena horizonnya sangat besar.",
             ]),
            ("4. Teorema Tanpa Rambut (No-Hair Theorem) dan Jenis Solusi",
             [
                 "Menurut teorema tanpa rambut, lubang hitam yang stabil dapat dijelaskan sepenuhnya hanya oleh tiga besaran: "
                 "massa (M), muatan listrik (Q), dan momentum sudut (J). Detail lain dari bintang asalnya hilang. "
                 "Berdasarkan ketiga besaran tersebut dikenal empat solusi utama:",
                 "BULLET: Schwarzschild (1916): tidak berotasi dan tidak bermuatan.",
                 "BULLET: Reissner-Nordstrom (1916-1918): bermuatan listrik, tidak berotasi.",
                 "BULLET: Kerr (1963, ditemukan Roy Kerr): berotasi, tidak bermuatan. Model ini paling realistis untuk "
                 "lubang hitam di alam semesta.",
                 "BULLET: Kerr-Newman (1965): berotasi dan bermuatan.",
                 "Lubang hitam Kerr memiliki daerah di luar horizon yang disebut ergosfer. Di dalam ergosfer tidak ada benda "
                 "yang bisa diam relatif terhadap pengamat jauh karena ruang-waktu ikut terseret rotasi (frame dragging). "
                 "Roger Penrose pada tahun 1969 menunjukkan bahwa energi rotasi dapat diekstraksi dari ergosfer; mekanisme "
                 "ini disebut proses Penrose.",
             ]),
            ("5. Pembentukan dan Klasifikasi Berdasarkan Massa",
             [
                 "Lubang hitam bermassa bintang terbentuk ketika inti bintang masif (umumnya bintang awal lebih dari kira-kira "
                 "20 massa Matahari) kehabisan bahan bakar nuklir lalu runtuh gravitasi, sering disertai ledakan supernova. "
                 "Sisa inti yang massanya melebihi batas maksimum bintang neutron (batas Tolman-Oppenheimer-Volkoff, sekitar "
                 "2 sampai 3 massa Matahari) tidak dapat ditahan oleh tekanan degenerasi neutron sehingga runtuh menjadi "
                 "lubang hitam. Sebagai pembanding, batas Chandrasekhar untuk katai putih adalah sekitar 1,4 massa Matahari.",
                 "Berdasarkan massanya, lubang hitam dikelompokkan sebagai berikut:",
                 "TABLE: Kelas | Rentang massa | Contoh",
                 "TABLE: Bermassa bintang (stellar) | sekitar 3 - 100 M_sun | Cygnus X-1 (~21 M_sun), Gaia BH3 (~33 M_sun)",
                 "TABLE: Massa menengah (IMBH) | sekitar 100 - 100.000 M_sun | Sisa penggabungan GW190521 (~142 M_sun)",
                 "TABLE: Supermasif (SMBH) | sekitar 10^6 - 10^10 M_sun | Sagittarius A* (~4,3 juta M_sun), M87* (~6,5 miliar M_sun)",
                 "Cygnus X-1 adalah kandidat lubang hitam kuat pertama (diidentifikasi awal 1970-an) dalam sistem bintang ganda "
                 "sinar-X. Pengukuran tahun 2021 memperbarui massanya menjadi sekitar 21 massa Matahari. Sagittarius A* (Sgr A*) "
                 "adalah lubang hitam supermasif di pusat Galaksi Bima Sakti, berjarak sekitar 27.000 tahun cahaya dari Bumi, "
                 "dengan radius Schwarzschild sekitar 12,7 juta km (kira-kira 0,085 SA).",
             ]),
            ("6. Penghargaan Nobel Terkait",
             [
                 "Hadiah Nobel Fisika 2020 diberikan setengahnya kepada Roger Penrose atas bukti bahwa pembentukan lubang hitam "
                 "merupakan prediksi kuat Relativitas Umum, dan setengahnya lagi kepada Reinhard Genzel dan Andrea Ghez atas "
                 "penemuan objek kompak supermasif di pusat galaksi kita melalui pengamatan orbit bintang-bintang (misalnya "
                 "bintang S2) di sekitar Sgr A*.",
             ]),
        ],
        "referensi": [
            "Carroll, S. M. (2019). Spacetime and Geometry: An Introduction to General Relativity. Cambridge University Press.",
            "Schutz, B. (2009). A First Course in General Relativity (2nd ed.). Cambridge University Press.",
            "The Nobel Prize in Physics 2020 - Press release. NobelPrize.org.",
            "Miller-Jones, J. C. A. et al. (2021). Cygnus X-1 contains a 21-solar mass black hole. Science, 371, 1046-1049.",
        ],
    },
    # ------------------------------------------------------------------ 2
    {
        "file": "Dokumen_2_Termodinamika_dan_Radiasi_Hawking.pdf",
        "judul": "Dokumen 2 - Termodinamika Lubang Hitam dan Radiasi Hawking",
        "subjudul": "Teorema Luas, Entropi Bekenstein-Hawking, Suhu Hawking, Penguapan, dan Paradoks Informasi",
        "bagian": [
            ("1. Teorema Luas Hawking",
             [
                 "Pada tahun 1971 Stephen Hawking membuktikan teorema luas (area theorem): dalam fisika klasik, luas total "
                 "horizon peristiwa lubang hitam tidak pernah berkurang terhadap waktu. Jika dua lubang hitam bergabung, luas "
                 "horizon lubang hitam akhir harus lebih besar atau sama dengan jumlah luas horizon kedua lubang hitam awal. "
                 "Sifat \"tidak pernah berkurang\" ini mirip dengan entropi pada hukum kedua termodinamika.",
                 "Untuk lubang hitam Schwarzschild, luas horizon adalah:",
                 "EQ: A = 4 pi r_s^2 = 16 pi G^2 M^2 / c^4",
                 "Untuk lubang hitam bermassa 1 massa Matahari, luas horizonnya sekitar 110 km^2.",
             ]),
            ("2. Entropi Bekenstein-Hawking",
             [
                 "Jacob Bekenstein (1972-1973) mengusulkan bahwa lubang hitam memiliki entropi yang sebanding dengan luas "
                 "horizonnya, bukan dengan volumenya. Setelah Hawking menemukan radiasi lubang hitam, konstanta "
                 "kesebandingannya ditetapkan sehingga diperoleh rumus entropi Bekenstein-Hawking:",
                 "EQ: S_BH = k_B c^3 A / (4 G hbar) = k_B A / (4 l_P^2)",
                 "dengan k_B konstanta Boltzmann, hbar konstanta Planck tereduksi, dan l_P = sqrt(G hbar / c^3) ~ 1,6 x 10^-35 m "
                 "adalah panjang Planck. Lubang hitam 1 massa Matahari memiliki entropi sekitar 10^77 k_B, jauh lebih besar "
                 "daripada entropi Matahari itu sendiri (sekitar 10^58 k_B). Fakta bahwa entropi sebanding dengan luas "
                 "menjadi inspirasi prinsip holografik dalam fisika teoretis.",
             ]),
            ("3. Empat Hukum Mekanika Lubang Hitam",
             [
                 "James Bardeen, Brandon Carter, dan Stephen Hawking (1973) merumuskan empat hukum mekanika lubang hitam yang "
                 "analog dengan empat hukum termodinamika:",
                 "BULLET: Hukum ke-0: gravitasi permukaan (surface gravity, kappa) bernilai konstan di seluruh horizon lubang "
                 "hitam yang stasioner (analog suhu yang seragam pada kesetimbangan termal).",
                 "BULLET: Hukum ke-1: dM = (kappa / 8 pi G) dA + Omega dJ + Phi dQ (analog kekekalan energi dE = T dS + kerja).",
                 "BULLET: Hukum ke-2: luas horizon tidak pernah berkurang, dA >= 0 (analog dS >= 0).",
                 "BULLET: Hukum ke-3: gravitasi permukaan kappa tidak dapat diturunkan menjadi nol melalui sejumlah proses "
                 "berhingga (analog suhu nol mutlak tidak dapat dicapai).",
             ]),
            ("4. Radiasi Hawking dan Suhu Hawking",
             [
                 "Pada tahun 1974 Hawking menggabungkan teori medan kuantum dengan Relativitas Umum dan menemukan bahwa lubang "
                 "hitam tidak sepenuhnya hitam: lubang hitam memancarkan radiasi termal yang kini disebut radiasi Hawking. "
                 "Secara sederhana, fluktuasi kuantum di dekat horizon menghasilkan pasangan partikel; salah satunya lolos "
                 "sebagai radiasi, sedangkan pasangannya yang berenergi negatif jatuh ke dalam dan mengurangi massa lubang hitam.",
                 "Suhu radiasi Hawking untuk lubang hitam Schwarzschild adalah:",
                 "EQ: T_H = hbar c^3 / (8 pi G M k_B) ~ 6,17 x 10^-8 K x (M_sun / M)",
                 "Suhu Hawking berbanding terbalik dengan massa: makin kecil lubang hitam, makin panas. Lubang hitam 1 massa "
                 "Matahari bersuhu hanya sekitar 62 nanokelvin, jauh lebih dingin daripada radiasi latar belakang gelombang "
                 "mikro kosmik (CMB) yang bersuhu 2,725 K. Akibatnya, lubang hitam bermassa bintang saat ini menyerap lebih "
                 "banyak energi dari CMB daripada yang dipancarkannya. Lubang hitam baru akan berada pada suhu yang sama "
                 "dengan CMB jika massanya sekitar 4,5 x 10^22 kg, yaitu sedikit lebih kecil dari massa Bulan (7,35 x 10^22 kg).",
                 "Lubang hitam memiliki kapasitas panas negatif, C = -8 pi G M^2 k_B / (hbar c). Artinya, ketika lubang hitam "
                 "kehilangan energi melalui radiasi, suhunya justru naik sehingga penguapannya makin cepat.",
             ]),
            ("5. Penguapan Lubang Hitam",
             [
                 "Karena terus memancarkan radiasi Hawking, lubang hitam yang terisolasi perlahan kehilangan massa dan akhirnya "
                 "menguap. Dengan pendekatan hanya memancarkan foton, waktu penguapan adalah:",
                 "EQ: t_evap = 5120 pi G^2 M^3 / (hbar c^4) ~ 2,1 x 10^67 tahun x (M / M_sun)^3",
                 "Waktu ini sebanding dengan pangkat tiga massa. Lubang hitam 1 massa Matahari memerlukan sekitar 2,1 x 10^67 "
                 "tahun untuk menguap, jauh lebih lama dari umur alam semesta (sekitar 13,8 miliar tahun = 1,38 x 10^10 tahun). "
                 "Hanya lubang hitam primordial yang sangat kecil (massa awal sekitar 10^11 - 10^12 kg) yang mungkin sedang "
                 "menguap pada zaman sekarang.",
             ]),
            ("6. Paradoks Informasi",
             [
                 "Radiasi Hawking bersifat termal, sehingga tampaknya tidak membawa informasi tentang materi yang jatuh ke "
                 "lubang hitam. Jika lubang hitam menguap seluruhnya, informasi tersebut seolah lenyap; hal ini bertentangan "
                 "dengan prinsip kesatuan (unitarity) mekanika kuantum. Masalah ini dikenal sebagai paradoks informasi lubang "
                 "hitam. Don Page (1993) menunjukkan bahwa jika informasi tetap terjaga, entropi keterkaitan radiasi harus "
                 "naik lalu turun kembali setelah kira-kira separuh lubang hitam menguap (\"waktu Page\"); grafiknya dikenal "
                 "sebagai kurva Page. Hingga kini paradoks informasi masih menjadi topik riset aktif dalam gravitasi kuantum.",
             ]),
        ],
        "referensi": [
            "Hawking, S. W. (1971). Gravitational radiation from colliding black holes. Physical Review Letters, 26, 1344.",
            "Bekenstein, J. D. (1973). Black holes and entropy. Physical Review D, 7, 2333.",
            "Bardeen, J. M., Carter, B., & Hawking, S. W. (1973). The four laws of black hole mechanics. Commun. Math. Phys., 31, 161.",
            "Hawking, S. W. (1974). Black hole explosions? Nature, 248, 30-31.",
            "Page, D. N. (1993). Information in black hole radiation. Physical Review Letters, 71, 3743.",
        ],
    },
    # ------------------------------------------------------------------ 3
    {
        "file": "Dokumen_3_Pengamatan_Lubang_Hitam.pdf",
        "judul": "Dokumen 3 - Pengamatan Lubang Hitam",
        "subjudul": "Gelombang Gravitasi (LIGO-Virgo-KAGRA), Event Horizon Telescope, dan Penemuan Terbaru",
        "bagian": [
            ("1. Gelombang Gravitasi dan Detektornya",
             [
                 "Gelombang gravitasi adalah riak ruang-waktu yang merambat dengan kelajuan cahaya, dihasilkan oleh massa "
                 "yang dipercepat, misalnya dua lubang hitam yang saling mengorbit lalu bergabung. Gelombang ini diukur "
                 "menggunakan interferometer laser Michelson berukuran raksasa yang mendeteksi perubahan panjang lengan "
                 "yang sangat kecil (regangan atau strain, h = Delta L / L, dalam orde 10^-21).",
                 "BULLET: LIGO (Laser Interferometer Gravitational-Wave Observatory), Amerika Serikat: dua detektor di Hanford "
                 "(Washington) dan Livingston (Louisiana), panjang lengan masing-masing 4 km.",
                 "BULLET: Virgo, di Cascina dekat Pisa, Italia: panjang lengan 3 km.",
                 "BULLET: KAGRA, di Tambang Kamioka, Jepang: panjang lengan 3 km, dibangun di bawah tanah dan memakai cermin "
                 "safir kriogenik untuk mengurangi derau.",
                 "Ketiganya bekerja sama sebagai kolaborasi LIGO-Virgo-KAGRA (LVK). Pengamatan dilakukan dalam beberapa "
                 "periode yang disebut observing run: O1 (2015-2016), O2 (2016-2017), O3 (2019-2020), dan O4 (dimulai 24 Mei 2023).",
             ]),
            ("2. GW150914: Deteksi Langsung Pertama",
             [
                 "Pada 14 September 2015 pukul 09:50:45 UTC kedua detektor LIGO menangkap sinyal GW150914, yaitu deteksi "
                 "langsung pertama gelombang gravitasi sekaligus bukti pertama keberadaan pasangan lubang hitam yang bergabung. "
                 "Penemuan ini diumumkan pada 11 Februari 2016. Data utamanya:",
                 "TABLE: Parameter | Nilai GW150914",
                 "TABLE: Massa lubang hitam 1 | sekitar 36 M_sun",
                 "TABLE: Massa lubang hitam 2 | sekitar 29 M_sun",
                 "TABLE: Massa lubang hitam akhir | sekitar 62 M_sun",
                 "TABLE: Energi yang dipancarkan | sekitar 3 M_sun c^2 (dalam waktu kurang dari 1 detik)",
                 "TABLE: Daya puncak | sekitar 3,6 x 10^49 W",
                 "TABLE: Jarak | sekitar 410 Mpc (kira-kira 1,3 miliar tahun cahaya)",
                 "TABLE: Regangan puncak | sekitar 1,0 x 10^-21",
                 "Frekuensi sinyal naik dari sekitar 35 Hz hingga sekitar 250 Hz dalam waktu sekitar 0,2 detik; pola naiknya "
                 "frekuensi dan amplitudo ini disebut chirp. Selisih waktu kedatangan sinyal di Livingston dan Hanford sekitar "
                 "7 milidetik. Hadiah Nobel Fisika 2017 diberikan kepada Rainer Weiss, Barry C. Barish, dan Kip S. Thorne atas "
                 "kontribusi menentukan pada detektor LIGO dan pengamatan gelombang gravitasi.",
             ]),
            ("3. Peristiwa Penting Lainnya",
             [
                 "BULLET: GW170817 (17 Agustus 2017): penggabungan dua bintang neutron yang juga teramati sebagai semburan "
                 "sinar gamma GRB 170817A dan kilonova di galaksi NGC 4993 (sekitar 40 Mpc). Peristiwa ini menandai awal "
                 "astronomi multi-pembawa pesan (multi-messenger astronomy).",
                 "BULLET: GW190521 (21 Mei 2019, diumumkan September 2020): penggabungan lubang hitam sekitar 85 dan 66 M_sun "
                 "menghasilkan lubang hitam sekitar 142 M_sun, bukti kuat pertama terbentuknya lubang hitam massa menengah.",
                 "BULLET: GW231123 (terdeteksi 23 November 2023 pada run O4, diumumkan 14 Juli 2025): penggabungan lubang hitam "
                 "paling masif yang pernah terdeteksi melalui gelombang gravitasi, dengan massa komponen sekitar 140 dan 100 "
                 "M_sun (total sekitar 225 M_sun) serta rotasi (spin) yang sangat cepat.",
                 "BULLET: GW250114 (terdeteksi 14 Januari 2025, dipublikasikan September 2025): sinyal paling jelas (paling "
                 "\"keras\") yang pernah tercatat, dengan rasio sinyal terhadap derau sekitar 80. Dua lubang hitam bermassa "
                 "sekitar 30-an M_sun bergabung. Luas horizon total sebelum penggabungan sekitar 240.000 km^2 dan luas horizon "
                 "akhir sekitar 400.000 km^2, sehingga peristiwa ini mengonfirmasi teorema luas Hawking (1971) dengan tingkat "
                 "keyakinan yang sangat tinggi.",
                 "Hingga katalog GWTC-4.0 yang dirilis tahun 2025, jumlah kandidat peristiwa gelombang gravitasi yang "
                 "tercatat telah melampaui 200 peristiwa, sebagian besar berupa penggabungan pasangan lubang hitam.",
             ]),
            ("4. Event Horizon Telescope (EHT)",
             [
                 "Event Horizon Telescope adalah jaringan teleskop radio di berbagai benua yang digabungkan dengan teknik "
                 "interferometri basis sangat panjang (VLBI, Very Long Baseline Interferometry) sehingga berfungsi seperti "
                 "satu teleskop virtual seukuran Bumi. EHT mengamati pada panjang gelombang 1,3 mm (frekuensi 230 GHz) dan "
                 "mencapai resolusi sudut sekitar 20 mikrodetik busur. Yang dipotret bukan lubang hitamnya, melainkan "
                 "\"bayangan\" lubang hitam: daerah gelap yang dikelilingi cincin terang dari gas panas yang cahayanya "
                 "dibelokkan gravitasi.",
                 "TABLE: Parameter | M87* | Sagittarius A* (Sgr A*)",
                 "TABLE: Lokasi | Pusat galaksi elips M87 (gugus Virgo) | Pusat Galaksi Bima Sakti",
                 "TABLE: Tanggal rilis citra | 10 April 2019 (data April 2017) | 12 Mei 2022 (data April 2017)",
                 "TABLE: Massa | sekitar 6,5 miliar M_sun | sekitar 4 juta M_sun",
                 "TABLE: Jarak | sekitar 55 juta tahun cahaya | sekitar 27.000 tahun cahaya",
                 "TABLE: Diameter cincin | sekitar 42 mikrodetik busur | sekitar 52 mikrodetik busur",
                 "Pada 2021 EHT merilis citra M87* dalam cahaya terpolarisasi yang menunjukkan struktur medan magnet di dekat "
                 "lubang hitam. Pada Januari 2024 EHT merilis citra M87* dari data tahun 2018 yang menunjukkan cincin dengan "
                 "ukuran yang sama (konsisten dengan Relativitas Umum), tetapi bagian paling terangnya bergeser sekitar 30 "
                 "derajat. Pada Maret 2024 EHT merilis citra terpolarisasi Sgr A* yang memperlihatkan medan magnet kuat dan "
                 "teratur, mirip dengan M87*. Karena Sgr A* jauh lebih kecil, gas di sekitarnya mengorbit dalam hitungan menit, "
                 "sehingga pencitraannya lebih sulit dibanding M87* yang berubah dalam hitungan hari hingga minggu.",
             ]),
            ("5. Lubang Hitam Tidur yang Ditemukan Gaia",
             [
                 "Wahana antariksa Gaia milik Badan Antariksa Eropa (ESA) mengukur posisi dan gerak bintang dengan sangat "
                 "presisi, sehingga dapat menemukan lubang hitam \"tidur\" (dormant) yang tidak menyerap materi, dari goyangan "
                 "orbit bintang pendampingnya. Gaia BH1 (diumumkan 2022) bermassa sekitar 9,6 M_sun dan berjarak sekitar "
                 "1.560 tahun cahaya, menjadikannya lubang hitam terdekat yang diketahui. Gaia BH3 (diumumkan April 2024) "
                 "bermassa sekitar 33 M_sun dan berjarak sekitar 1.926 tahun cahaya di rasi Aquila; Gaia BH3 merupakan lubang "
                 "hitam bermassa bintang paling masif yang diketahui di Galaksi Bima Sakti.",
             ]),
        ],
        "referensi": [
            "Abbott, B. P. et al. (LIGO & Virgo) (2016). Observation of Gravitational Waves from a Binary Black Hole Merger. PRL 116, 061102.",
            "Abbott, R. et al. (2020). GW190521: A Binary Black Hole Merger with a Total Mass of 150 M_sun. PRL 125, 101102.",
            "LIGO-Virgo-KAGRA Collaboration (2025). Press releases GW231123 (Juli 2025) dan GW250114 (September 2025). ligo.caltech.edu.",
            "Event Horizon Telescope Collaboration (2019, 2022, 2024). First M87 / Sgr A* Event Horizon Telescope Results. ApJL.",
            "Gaia Collaboration, Panuzzo, P. et al. (2024). Discovery of a dormant 33 solar-mass black hole in pre-release Gaia astrometry. A&A 686, L2.",
        ],
    },
]
