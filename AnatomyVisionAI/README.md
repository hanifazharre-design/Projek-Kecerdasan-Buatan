# AnatomyVision AI 🧠

Aplikasi web AI interaktif untuk mendeteksi organ tubuh manusia dari gambar dan memberikan edukasi terkait fungsi, sistem organ, serta fakta menarik medis. Aplikasi ini dibangun dengan menggunakan Python, Streamlit, dan TensorFlow/Keras.

## ✨ Fitur Utama
- **Deteksi Organ Berbasis AI**: Mengklasifikasi 10 jenis organ (Jantung, Paru-paru, Hati, Ginjal, Lambung, Otak, Mata, Hidung, Usus, Kulit).
- **Desain UI Modern**: Menggunakan Streamlit dengan kustomisasi CSS, warna yang elegan, dan layout responsif (mendukung desktop & mobile).
- **Preview & Progress Bar**: Menampilkan pratinjau gambar yang diupload dan animasi loading (progress bar) saat model melakukan ekstraksi fitur.
- **Informasi Edukasi Medis**: Setiap hasil prediksi akan menyertakan nama organ, tingkat kepercayaan model (confidence), fungsi biologis, sistem organ, dan fakta unik.
- **Riwayat Analisis**: Aplikasi menyimpan memori dari setiap deteksi pada sesi saat ini.

## 🚀 Cara Menjalankan (Instalasi)

1. **Clone atau Download** repositori ini ke komputer Anda.
2. Buka terminal atau Command Prompt dan navigasikan ke direktori proyek (`AnatomyVisionAI/`).
3. (Opsional namun disarankan) Buat dan aktifkan *Virtual Environment*:
   ```bash
   python -m venv venv
   
   # Untuk Windows:
   venv\Scripts\activate
   
   # Untuk Linux/Mac:
   source venv/bin/activate
   ```
4. Install library yang dibutuhkan melalui `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
5. Jalankan aplikasi web Streamlit:
   ```bash
   streamlit run app.py
   ```
6. Buka browser pada alamat `http://localhost:8501` untuk melihat antarmuka aplikasi.

## 📂 Struktur Direktori
```text
AnatomyVisionAI/
│
├── app.py                  # Script utama aplikasi antarmuka Streamlit
├── requirements.txt        # Daftar dependency library Python (TensorFlow, Streamlit, dll)
├── model/                  # Direktori penyimpanan model AI (.keras)
├── dataset/                # Direktori dataset gambar (kosong untuk repository ini)
├── assets/                 # Tempat menyimpan aset statis seperti logo (opsional)
├── pages/                  # Halaman tambahan Streamlit (opsional)
├── utils/                  # Kumpulan kode fungsional pendukung
│   ├── predict.py          # Logika prediksi AI dan pemrosesan gambar
│   └── organ_info.py       # Data statis informasi edukasi setiap organ
└── README.md
```

## 📝 Catatan Mengenai Model ML
Jika file model Keras (`model/organ_classifier.keras`) belum diletakkan di foldernya, aplikasi memiliki penanganan error yang baik dan akan otomatis beralih ke **Mode Simulasi (Mock Prediction)**. Dalam mode ini, AI akan mensimulasikan hasil klasifikasi acak. Hal ini ditujukan agar rancangan antarmuka (UI/UX) dan logika Streamlit tetap bisa didemonstrasikan meskipun tahap training model Machine Learning (dataset) belum selesai. 

Agar berfungsi sungguhan, letakkan model Convolutional Neural Network (CNN) Anda (hasil ekstensi `.keras`) di dalam folder `model/` dengan nama `organ_classifier.keras`. Pastikan model Anda dilatih dengan urutan kelas sesuai abjad yang ada di `utils/predict.py`.
