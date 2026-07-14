# 🚀 Panduan Deployment Streamlit Community Cloud

Panduan langkah demi langkah untuk men-deploy aplikasi **AnatomyVision AI** ke internet secara gratis menggunakan Streamlit Community Cloud.

## 1. Persiapan GitHub
1. Pastikan Anda memiliki akun [GitHub](https://github.com/).
2. Buat repositori baru (contoh: `anatomy-vision-ai`).
3. Upload/Push semua file proyek (termasuk folder `model/`, `pages/`, `utils/`, file `app.py`, dan `requirements.txt`).
4. **PENTING**: Pastikan file dataset (`dataset/`) **TIDAK ikut di-push** untuk menghemat ukuran memori repositori dan mempercepat proses deploy.

## 2. Penanganan Ukuran Model (Large File)
Platform GitHub membatasi ukuran file maksimal 100MB per file. Jika model `organ_classifier.keras` Anda lebih dari 100MB:
1. Anda wajib menggunakan **Git LFS (Large File Storage)**.
2. Install Git LFS di komputer Anda: `git lfs install`
3. Beri tahu Git LFS untuk melacak file Keras: `git lfs track "*.keras"`
4. Commit file `.gitattributes` beserta file model `.keras` Anda, lalu push ke GitHub.

*(Catatan: Jika model Anda ukurannya di bawah 100MB, Anda bisa mengabaikan langkah ini dan push secara normal).*

## 3. Penyesuaian `requirements.txt`
Untuk deployment di cloud gratis yang ringan dan agar tidak terjadi error bentrok sistem operasi (Linux server), gunakan pustaka headless.
Pastikan `requirements.txt` Anda seperti ini:
```text
streamlit>=1.28.0
tensorflow-cpu>=2.10.0   # Gunakan versi CPU untuk cloud gratis tanpa GPU
numpy>=1.23.0
Pillow>=9.0.0
opencv-python-headless>=4.6.0  # Wajib 'headless' untuk mencegah GUI error di server
pandas>=1.5.0
```

## 4. Eksekusi Deploy ke Streamlit Cloud
1. Kunjungi [Streamlit Community Cloud](https://share.streamlit.io/) dan *sign in* dengan akun GitHub Anda.
2. Klik tombol **New App**.
3. Pilih repositori GitHub Anda dari daftar *dropdown*.
4. Pada opsi *Branch*, pilih `main` atau `master`.
5. Pada *Main file path*, ketikkan: `app.py`.
6. Klik tombol biru **Deploy!**

Tunggu beberapa menit hingga Streamlit selesai mengunduh dan menginstal pustaka yang dibutuhkan (hanya memakan waktu lama di percobaan pertama). 
Setelah instalasi selesai, aplikasi Anda sudah *LIVE* dan bisa diakses oleh dosen maupun mahasiswa lainnya dengan menyebarkan URL aplikasi Anda!
