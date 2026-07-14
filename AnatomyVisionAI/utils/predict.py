import numpy as np
import tensorflow as tf
from PIL import Image
import cv2
import os
import time

# Daftar kelas organ tubuh yang dapat diprediksi oleh model.
# Urutan list ini harus sesuai dengan urutan index kelas saat pelatihan model.
CLASSES = [
    "Ginjal", "Hati", "Hidung", "Jantung", "Kulit", 
    "Lambung", "Mata", "Otak", "Paru-paru", "Usus"
]

# Menggunakan absolute path agar model dapat ditemukan darimana saja
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "model", "organ_classifier.keras")

def load_model():
    """
    Fungsi untuk memuat model Keras (Machine Learning).
    
    Returns:
        tf.keras.Model: Jika model berhasil ditemukan dan di-load.
        None: Jika model belum ada (akan memicu mode dummy/simulasi di UI).
    """
    if os.path.exists(MODEL_PATH):
        try:
            # Memuat model menggunakan Keras
            model = tf.keras.models.load_model(MODEL_PATH)
            return model
        except Exception as e:
            print(f"Error saat memuat model: {e}")
            return None
    else:
        # Mengembalikan None berarti aplikasi berjalan dalam mode simulasi (mock)
        return None

def process_image(image_file):
    """
    Fungsi preprocessing untuk mengubah gambar dari user menjadi 
    tensor yang siap dimasukkan ke dalam model ML.
    
    Langkah:
    1. Buka gambar, ubah ke array numpy.
    2. Hapus alpha channel jika gambar berformat PNG/RGBA.
    3. Resize ke ukuran yang disyaratkan model (misal: 224x224).
    4. Normalisasi nilai pixel (0-1).
    5. Tambahkan dimensi batch.
    """
    # 1. Buka gambar menggunakan modul Pillow
    img = Image.open(image_file)
    
    # 2. Konversi gambar ke format array numerik numpy
    img_array = np.array(img)
    
    # 3. Handle jika gambar RGBA (punya alpha channel), ubah ke RGB
    if img_array.shape[-1] == 4:
        img_array = cv2.cvtColor(img_array, cv2.COLOR_RGBA2RGB)
    
    # 4. Resize gambar sesuai input shape dari model (contoh standar: 224x224)
    img_resized = cv2.resize(img_array, (224, 224))
    
    # 5. Normalisasi nilai pixel dari rentang 0-255 menjadi 0.0 - 1.0
    img_normalized = img_resized / 255.0
    
    # 6. Tambahkan dimensi array di indeks 0 untuk batching. 
    # Shape berubah dari (224, 224, 3) menjadi (1, 224, 224, 3)
    img_expanded = np.expand_dims(img_normalized, axis=0)
    
    return img_expanded

def predict_organ(image_file, model):
    """
    Fungsi untuk memprediksi gambar yang diberikan.
    
    Args:
        image_file: File gambar dari uploader Streamlit.
        model: Objek Keras model.
        
    Returns:
        tuple (str, float): (Nama organ, tingkat kepercayaan dalam persentase)
    """
    # Delay buatan untuk mensimulasikan waktu komputasi agar animasi UI terlihat
    time.sleep(1.0)
    
    # Jika model ML sebenarnya berhasil di-load
    if model is not None:
        # Preprocessing gambar
        processed_img = process_image(image_file)
        
        # Lakukan prediksi (feed-forward ke jaringan saraf tiruan)
        predictions = model.predict(processed_img)
        
        # Ambil index probabilitas tertinggi dari hasil output model (Softmax/Sigmoid)
        class_idx = np.argmax(predictions[0])
        
        # Dapatkan nilai probabilitasnya (skala 0-1) dan konversi ke persen
        confidence = float(predictions[0][class_idx]) * 100
        
        # Ambil nama organ berdasarkan index
        organ_name = CLASSES[class_idx]
        return organ_name, confidence
        
    else:
        # MOCK PREDICTION (Mode Simulasi)
        # Blok ini dieksekusi jika file model AI belum dibuat/di-train.
        # Bertujuan agar UI Streamlit tetap bisa didemonstrasikan.
        import random
        organ_name = random.choice(CLASSES)
        # Hasilkan probabilitas acak antara 75% hingga 99.5%
        confidence = random.uniform(75.0, 99.5)
        return organ_name, confidence
