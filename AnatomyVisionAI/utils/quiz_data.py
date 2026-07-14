# utils/quiz_data.py

QUIZ_LEVELS = [
    {"id": 1, "nama": "Pengenalan Organ Tubuh", "deskripsi": "Mengenal nama dan letak organ utama.", "jumlah_soal": 5, "min_lulus": 3},
    {"id": 2, "nama": "Fungsi Organ Tubuh", "deskripsi": "Fungsi masing-masing organ vital.", "jumlah_soal": 5, "min_lulus": 3},
    {"id": 3, "nama": "Sistem Organ Manusia", "deskripsi": "Pencernaan, pernapasan, saraf, dll.", "jumlah_soal": 5, "min_lulus": 3},
    {"id": 4, "nama": "Identifikasi Organ dari Gambar", "deskripsi": "Menebak organ berdasarkan gambar medis.", "jumlah_soal": 5, "min_lulus": 3},
    {"id": 5, "nama": "Hubungan Antar Organ", "deskripsi": "Cara organ bekerja sama dalam tubuh.", "jumlah_soal": 5, "min_lulus": 3},
    {"id": 6, "nama": "Penyakit pada Organ", "deskripsi": "Penyakit umum dan organ yang terdampak.", "jumlah_soal": 5, "min_lulus": 4},
    {"id": 7, "nama": "Anatomi Detail", "deskripsi": "Struktur bagian-bagian mikroskopis organ.", "jumlah_soal": 5, "min_lulus": 4},
    {"id": 8, "nama": "Fisiologi Manusia", "deskripsi": "Cara kerja organ secara ilmiah.", "jumlah_soal": 5, "min_lulus": 4},
    {"id": 9, "nama": "Kasus Klinis (Clinical Case)", "deskripsi": "Analisis gejala medis pada pasien.", "jumlah_soal": 5, "min_lulus": 4},
    {"id": 10, "nama": "Professional Challenge", "deskripsi": "Campuran seluruh materi tingkat dewa.", "jumlah_soal": 10, "min_lulus": 8}
]

QUIZ_DB = {
    1: [
        {"q": "Organ terbesar pada tubuh manusia secara keseluruhan adalah...", "options": ["Hati", "Kulit", "Usus", "Otak"], "a": "Kulit", "hint": "Organ ini menutupi seluruh tubuhmu.", "organ": "Kulit"},
        {"q": "Organ utama yang bertugas memompa darah ke seluruh tubuh adalah...", "options": ["Paru-paru", "Ginjal", "Jantung", "Lambung"], "a": "Jantung", "hint": "Ukurannya sebesar kepalan tangan di dada kiri.", "organ": "Jantung"},
        {"q": "Organ yang digunakan untuk memproses informasi visual (melihat) adalah...", "options": ["Telinga", "Mata", "Hidung", "Otak"], "a": "Mata", "hint": "Ada di wajahmu.", "organ": "Mata"},
        {"q": "Organ internal terbesar dalam tubuh manusia adalah...", "options": ["Hati", "Paru-paru", "Jantung", "Usus Besar"], "a": "Hati", "hint": "Warnanya merah kecoklatan di perut kanan atas.", "organ": "Hati"},
        {"q": "Organ yang bertanggung jawab untuk bernapas adalah...", "options": ["Jantung", "Ginjal", "Paru-paru", "Lambung"], "a": "Paru-paru", "hint": "Berhubungan dengan oksigen.", "organ": "Paru-paru"}
    ],
    2: [
        {"q": "Apa fungsi utama dari hati (liver)?", "options": ["Menyaring darah dan memproduksi empedu", "Mencerna protein", "Menghasilkan sel darah merah", "Memompa darah"], "a": "Menyaring darah dan memproduksi empedu", "hint": "Berfungsi sebagai pabrik detoks tubuh.", "organ": "Hati"},
        {"q": "Organ yang berfungsi menyaring limbah dari darah menjadi urine adalah...", "options": ["Lambung", "Hati", "Usus", "Ginjal"], "a": "Ginjal", "hint": "Berbentuk seperti kacang merah.", "organ": "Ginjal"},
        {"q": "Tempat terjadinya pertukaran oksigen dan karbon dioksida adalah...", "options": ["Jantung", "Paru-paru", "Kulit", "Hidung"], "a": "Paru-paru", "hint": "Terjadi di alveolus.", "organ": "Paru-paru"},
        {"q": "Pencernaan mekanik dan kimiawi utama makanan terjadi di...", "options": ["Usus Buntu", "Lambung", "Tenggorokan", "Hati"], "a": "Lambung", "hint": "Menghasilkan asam klorida (HCl).", "organ": "Lambung"},
        {"q": "Pusat kendali utama tubuh untuk tindakan sadar dan tak sadar adalah...", "options": ["Jantung", "Tulang Belakang", "Otak", "Saraf Tepi"], "a": "Otak", "hint": "Dilindungi oleh tulang tengkorak.", "organ": "Otak"}
    ],
    3: [
        {"q": "Jantung, pembuluh darah vena, dan arteri termasuk dalam sistem...", "options": ["Sistem Pencernaan", "Sistem Peredaran Darah", "Sistem Saraf", "Sistem Ekskresi"], "a": "Sistem Peredaran Darah", "hint": "Berhubungan dengan kardiovaskular.", "organ": "Jantung"},
        {"q": "Ginjal, kandung kemih, dan uretra adalah bagian dari...", "options": ["Sistem Ekskresi", "Sistem Pencernaan", "Sistem Endokrin", "Sistem Imun"], "a": "Sistem Ekskresi", "hint": "Sistem pembuangan cairan sisa.", "organ": "Ginjal"},
        {"q": "Lambung, hati, dan usus saling bekerja sama dalam...", "options": ["Sistem Saraf", "Sistem Pernapasan", "Sistem Pencernaan", "Sistem Integumen"], "a": "Sistem Pencernaan", "hint": "Mengolah makanan yang kamu makan.", "organ": "Lambung"},
        {"q": "Sistem yang melindungi tubuh dari patogen dan penyakit disebut...", "options": ["Sistem Imun", "Sistem Limfatik", "Sistem Sirkulasi", "Sistem Endokrin"], "a": "Sistem Imun", "hint": "Sistem kekebalan tubuh.", "organ": "Hati"},
        {"q": "Otak dan sumsum tulang belakang adalah pusat dari...", "options": ["Sistem Koordinasi", "Sistem Peredaran Darah", "Sistem Saraf Pusat", "Sistem Gerak"], "a": "Sistem Saraf Pusat", "hint": "SSP (Central Nervous System).", "organ": "Otak"}
    ],
    4: [
        {"q": "Organ apakah ini?", "img": "https://cdn-icons-png.flaticon.com/512/2854/2854070.png", "options": ["Jantung", "Otak", "Ginjal", "Hati"], "a": "Otak", "hint": "Pusat sistem saraf.", "organ": "Otak"},
        {"q": "Berdasarkan gambar organ di atas, organ ini berfungsi untuk...", "img": "https://cdn-icons-png.flaticon.com/512/3003/3003254.png", "options": ["Berpikir", "Memompa Darah", "Mencerna makanan", "Melihat"], "a": "Memompa Darah", "hint": "Ini adalah Jantung.", "organ": "Jantung"},
        {"q": "Gambar di atas menunjukkan sistem pernapasan. Organ utamanya adalah...", "img": "https://cdn-icons-png.flaticon.com/512/3356/3356066.png", "options": ["Paru-paru", "Ginjal", "Hidung", "Tenggorokan"], "a": "Paru-paru", "hint": "Ada sepasang di rongga dada.", "organ": "Paru-paru"},
        {"q": "Organ yang terlihat seperti dua buah kacang ini adalah...", "img": "https://cdn-icons-png.flaticon.com/512/2854/2854026.png", "options": ["Hati", "Pankreas", "Limpa", "Ginjal"], "a": "Ginjal", "hint": "Menghasilkan urine.", "organ": "Ginjal"},
        {"q": "Bentuknya seperti kantong dan menghasilkan asam kuat. Organ apa ini?", "img": "https://cdn-icons-png.flaticon.com/512/2854/2854045.png", "options": ["Usus", "Lambung", "Hati", "Kandung Kemih"], "a": "Lambung", "hint": "Asam lambung (HCl).", "organ": "Lambung"}
    ],
    5: [
        {"q": "Organ yang bekerja sama dengan paru-paru untuk mengedarkan oksigen adalah...", "options": ["Ginjal", "Hati", "Jantung", "Otak"], "a": "Jantung", "hint": "Memompa darah beroksigen dari paru-paru.", "organ": "Jantung"},
        {"q": "Hati menghasilkan empedu, empedu ini akan digunakan di organ mana untuk memecah lemak?", "options": ["Lambung", "Usus Halus", "Usus Besar", "Pankreas"], "a": "Usus Halus", "hint": "Bagian duodenum (usus dua belas jari).", "organ": "Hati"},
        {"q": "Sistem saraf memberikan sinyal dari otak agar organ pencernaan bergerak meremas makanan. Gerakan ini disebut...", "options": ["Peristaltik", "Sirkulasi", "Ekskresi", "Respirasi"], "a": "Peristaltik", "hint": "Gerakan bergelombang di usus dan kerongkongan.", "organ": "Usus"},
        {"q": "Nutrisi yang diserap oleh usus halus akan dibawa pertama kali ke organ mana melalui Vena Porta Hepatica?", "options": ["Jantung", "Ginjal", "Otak", "Hati"], "a": "Hati", "hint": "Untuk disaring dari racun terlebih dahulu.", "organ": "Hati"},
        {"q": "Selain menyaring darah, ginjal juga memproduksi hormon eritropoietin yang merangsang...", "options": ["Produksi sel darah merah di tulang", "Detak jantung", "Penyerapan kalsium", "Pencernaan protein"], "a": "Produksi sel darah merah di tulang", "hint": "Ada kata 'eritro' yang berarti merah.", "organ": "Ginjal"}
    ],
    6: [
        {"q": "Penyakit Hepatitis A, B, dan C menyerang organ...", "options": ["Paru-paru", "Otak", "Hati", "Ginjal"], "a": "Hati", "hint": "Menyebabkan penyakit kuning.", "organ": "Hati"},
        {"q": "Penyakit dimana alveolus terisi cairan (infeksi) disebut Pneumonia. Organ mana yang terdampak?", "options": ["Jantung", "Lambung", "Paru-paru", "Hidung"], "a": "Paru-paru", "hint": "Berhubungan dengan pernapasan.", "organ": "Paru-paru"},
        {"q": "Gagal ginjal menyebabkan tubuh tidak bisa...", "options": ["Mengedarkan oksigen", "Menyaring limbah darah", "Mencerna karbohidrat", "Memproduksi insulin"], "a": "Menyaring limbah darah", "hint": "Sehingga butuh cuci darah (hemodialisis).", "organ": "Ginjal"},
        {"q": "Tukak lambung (Maag akut) disebabkan oleh luka pada dinding organ...", "options": ["Usus Besar", "Lambung", "Hati", "Kerongkongan"], "a": "Lambung", "hint": "Terkena paparan asam berlebih.", "organ": "Lambung"},
        {"q": "Penyakit Alzheimer secara perlahan merusak memori dan kemampuan berpikir karena kerusakan pada...", "options": ["Jantung", "Mata", "Otak", "Saraf Tulang Belakang"], "a": "Otak", "hint": "Pusat kognitif manusia.", "organ": "Otak"}
    ],
    7: [
        {"q": "Atrium kanan dan ventrikel kiri merupakan bagian struktural dari organ...", "options": ["Paru-paru", "Jantung", "Otak", "Ginjal"], "a": "Jantung", "hint": "Ruang pemompa.", "organ": "Jantung"},
        {"q": "Nefron adalah unit fungsional terkecil penyaring darah yang terdapat di dalam...", "options": ["Hati", "Limpa", "Ginjal", "Paru-paru"], "a": "Ginjal", "hint": "Setiap ginjal memiliki jutaan nefron.", "organ": "Ginjal"},
        {"q": "Lobus frontalis, parietalis, oksipitalis, dan temporalis adalah bagian dari anatomi...", "options": ["Otak", "Paru-paru", "Hati", "Jantung"], "a": "Otak", "hint": "Mengatur pikiran, visual, dan memori.", "organ": "Otak"},
        {"q": "Bronkiolus dan alveolus adalah struktur saluran udara yang ada di dalam...", "options": ["Hidung", "Tenggorokan", "Paru-paru", "Jantung"], "a": "Paru-paru", "hint": "Mirip seperti cabang pohon di dalam dada.", "organ": "Paru-paru"},
        {"q": "Kornea, iris, retina, dan makula merupakan struktur anatomi dari...", "options": ["Telinga", "Kulit", "Mata", "Hidung"], "a": "Mata", "hint": "Untuk menangkap cahaya.", "organ": "Mata"}
    ],
    8: [
        {"q": "Mengapa ginjal mampu menyaring darah?", "options": ["Karena memiliki jutaan nefron dengan glomerulus", "Karena mengandung asam kuat", "Karena memiliki otot pompa mekanik", "Karena menghasilkan sel darah putih"], "a": "Karena memiliki jutaan nefron dengan glomerulus", "hint": "Glomerulus adalah jaringan kapiler darah.", "organ": "Ginjal"},
        {"q": "Bagaimana cara paru-paru menukar oksigen ke dalam darah?", "options": ["Melalui proses difusi pasif di dinding alveolus", "Melalui pompa otot pernapasan", "Melalui sekresi enzim", "Melalui osmosis di bronkus"], "a": "Melalui proses difusi pasif di dinding alveolus", "hint": "Gas berpindah dari konsentrasi tinggi ke rendah.", "organ": "Paru-paru"},
        {"q": "Apa mekanisme fisiologis utama lambung mencerna protein?", "options": ["Menyerap langsung lewat pembuluh kapiler", "Menggunakan empedu", "Menghasilkan pepsin dan asam klorida (HCl)", "Menggunakan gerakan peristaltik usus besar"], "a": "Menghasilkan pepsin dan asam klorida (HCl)", "hint": "Enzim spesifik untuk protein adalah pepsin.", "organ": "Lambung"},
        {"q": "Sistem konduksi jantung (nodus SA) berfungsing untuk...", "options": ["Membuat sel darah baru", "Menghasilkan impuls listrik agar jantung berdetak", "Menyaring racun darah", "Menutup katup jantung"], "a": "Menghasilkan impuls listrik agar jantung berdetak", "hint": "Nodus SA adalah 'pacemaker' alami.", "organ": "Jantung"},
        {"q": "Bagaimana kulit berfungsi meregulasi suhu tubuh?", "options": ["Dengan memproduksi vitamin D", "Dengan mengeluarkan keringat dan vasodilatasi pembuluh darah", "Dengan menumbuhkan rambut tebal", "Dengan mengunci pori-pori sepanjang hari"], "a": "Dengan mengeluarkan keringat dan vasodilatasi pembuluh darah", "hint": "Keringat menguap membawa panas tubuh.", "organ": "Kulit"}
    ],
    9: [
        {"q": "KASUS: Pasien datang dengan keluhan sesak napas luar biasa, batuk terus menerus, dan hasil X-Ray menunjukkan penumpukan cairan di alveolus. Organ yang gagal berfungsi adalah...", "options": ["Jantung", "Ginjal", "Hati", "Paru-paru"], "a": "Paru-paru", "hint": "Gejala Pneumonia.", "organ": "Paru-paru"},
        {"q": "KASUS: Seseorang sering mengeluh nyeri di perut kanan atas, mata menguning (jaundice), dan warna urine gelap. Kemungkinan besar pasien mengalami gangguan pada...", "options": ["Hati", "Lambung", "Ginjal", "Usus"], "a": "Hati", "hint": "Penyakit kuning (Bilirubin menumpuk).", "organ": "Hati"},
        {"q": "KASUS: Pasien mengeluh nyeri dada sebelah kiri yang menjalar ke lengan kiri dan leher, serta berkeringat dingin. Ini merupakan tanda bahaya (emergency) untuk organ...", "options": ["Paru-paru", "Jantung", "Lambung", "Limpa"], "a": "Jantung", "hint": "Tanda serangan jantung ringan/berat (Angina/Infarction).", "organ": "Jantung"},
        {"q": "KASUS: Cek darah menunjukkan kadar Kreatinin dan Ureum pasien sangat tinggi. Selain itu pasien mengalami pembengkakan (edema) di kaki karena kelebihan air. Organ apa yang bermasalah?", "options": ["Ginjal", "Hati", "Jantung", "Kandung Kemih"], "a": "Ginjal", "hint": "Fungsi filtrasinya rusak.", "organ": "Ginjal"},
        {"q": "KASUS: Pasien tiba-tiba mengalami kesulitan bicara, wajah sisi kanan terkulai, dan kelumpuhan pada lengan kanan. Organ spesifik yang mengalami kekurangan suplai darah (stroke) adalah...", "options": ["Saraf Tepi", "Otot Wajah", "Otak", "Jantung"], "a": "Otak", "hint": "Pusat saraf pusat rusak.", "organ": "Otak"}
    ],
    10: [
        {"q": "KASUS SULIT: Seorang pasien menderita sirosis hepatis parah. Mengapa ia dapat mengalami muntah darah kronis (ruptur varises esofagus)?", "options": ["Karena virus berpindah ke kerongkongan", "Karena hipertensi portal membuat darah berbalik arah membesarkan pembuluh kerongkongan", "Karena asam lambung naik ke kerongkongan", "Karena lambung gagal mencerna"], "a": "Karena hipertensi portal membuat darah berbalik arah membesarkan pembuluh kerongkongan", "hint": "Darah tidak bisa masuk ke Hati yang mengeras.", "organ": "Hati"},
        {"q": "Enzim amilase, lipase, dan tripsin utamanya disekresikan oleh organ pembantu pencernaan bernama...", "options": ["Hati", "Pankreas", "Lambung", "Empedu"], "a": "Pankreas", "hint": "Organ di balik lambung penyebab diabetes jika rusak."},
        {"q": "Jika lobus oksipital pada otak manusia rusak akibat benturan keras, apa yang terjadi?", "options": ["Pasien menjadi buta / hilang penglihatan", "Pasien lumpuh", "Pasien hilang ingatan", "Pasien tidak bisa bicara"], "a": "Pasien menjadi buta / hilang penglihatan", "hint": "Lobus belakang otak adalah pusat visual.", "organ": "Otak"},
        {"q": "Apa yang menghubungkan ginjal dengan kandung kemih?", "options": ["Uretra", "Ureter", "Aorta", "Vena Cava"], "a": "Ureter", "hint": "Salurannya berakhiran -er, bukan -ra.", "organ": "Ginjal"},
        {"q": "Dimanakah sel darah merah (Eritrosit) yang sudah tua/rusak dihancurkan secara masif?", "options": ["Ginjal dan Pankreas", "Hati dan Limpa", "Paru-paru dan Jantung", "Otak dan Kulit"], "a": "Hati dan Limpa", "hint": "Organ penyaring racun dan organ kecil di perut kiri atas.", "organ": "Hati"},
        {"q": "Katup yang membatasi Atrium Kiri dan Ventrikel Kiri pada Jantung disebut...", "options": ["Katup Trikuspid", "Katup Bikuspid (Mitral)", "Katup Aorta", "Katup Pulmonal"], "a": "Katup Bikuspid (Mitral)", "hint": "Ada kata 'Bi' yang artinya dua daun.", "organ": "Jantung"},
        {"q": "KASUS: Kadar gula darah pasien selalu di atas 300 mg/dL. Dokter mengatakan hormon insulin pasien tidak diproduksi. Sel manakah yang rusak?", "options": ["Sel Beta Pankreas", "Sel Alpha Pankreas", "Sel Kupffer Hati", "Nefron Ginjal"], "a": "Sel Beta Pankreas", "hint": "Sel pembuat Insulin."},
        {"q": "Saraf kranial ke-1 (Nervus Olfaktorius) bertugas untuk menyampaikan impuls saraf mengenai...", "options": ["Penglihatan", "Penciuman (Hidung)", "Pendengaran", "Gerak Lidah"], "a": "Penciuman (Hidung)", "hint": "Olfaktorius berkaitan dengan aroma.", "organ": "Hidung"},
        {"q": "Pada paru-paru, lapisan pelindung ganda yang menyelubungi paru dan dinding dada disebut...", "options": ["Perikardium", "Pleura", "Meninges", "Peritoneum"], "a": "Pleura", "hint": "Kalau meradang disebut Pleuritis.", "organ": "Paru-paru"},
        {"q": "Organ ini mengekstrak air, garam, dan vitamin dari ampas pencernaan padat sebelum dibuang. Apakah itu?", "options": ["Usus Halus", "Lambung", "Usus Besar (Kolon)", "Ginjal"], "a": "Usus Besar (Kolon)", "hint": "Tempat terbentuknya feses padat.", "organ": "Usus"}
    ]
}
