import os
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import ResNet50V2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam

# ==========================================
# KONFIGURASI HYPERPARAMETER & FOLDER
# ==========================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
MODEL_SAVE_PATH = os.path.join(BASE_DIR, "model", "organ_classifier.keras")
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 3

# Daftar kelas organ (sesuai folder dataset)
CLASSES = [
    "Ginjal", "Hati", "Hidung", "Jantung", "Kulit", 
    "Lambung", "Mata", "Otak", "Paru-paru", "Usus"
]

def create_model(num_classes):
    """
    Membangun arsitektur model CNN menggunakan teknik Transfer Learning.
    Menggunakan ResNet50V2 (pretrained ImageNet) sebagai base model.
    """
    # 1. Load pretrained ResNet50V2 tanpa layer klasifikasi terakhir
    base_model = ResNet50V2(
        weights='imagenet', 
        include_top=False, 
        input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3)
    )
    
    # 2. Freeze base model agar weight aslinya (ImageNet) tidak rusak saat awal training
    base_model.trainable = False
    
    # 3. Tambahkan custom classifier layer di atasnya
    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(128, activation='relu')(x)
    x = Dropout(0.5)(x) # Mencegah overfitting
    predictions = Dense(num_classes, activation='softmax')(x)
    
    # 4. Gabungkan menjadi model akhir
    model = Model(inputs=base_model.input, outputs=predictions)
    
    # 5. Compile model
    model.compile(
        optimizer=Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model

def train():
    print("Memulai proses persiapan data...")
    
    # Cek ketersediaan folder dataset
    if not os.path.exists(DATASET_DIR):
        print(f"ERROR: Folder dataset tidak ditemukan di '{DATASET_DIR}'.")
        print("Pastikan Anda sudah menyiapkan struktur folder dataset seperti:")
        print("dataset/\n  ├─ Jantung/\n  ├─ Paru-paru/\n  └─ ...")
        return

    # Augmentasi Data (menghasilkan variasi gambar untuk mencegah overfitting)
    datagen = ImageDataGenerator(
        rescale=1./255,          # Normalisasi nilai piksel
        rotation_range=20,       # Rotasi acak
        width_shift_range=0.2,   # Geser horizontal
        height_shift_range=0.2,  # Geser vertikal
        shear_range=0.2,         # Distorsi geser
        zoom_range=0.2,          # Zoom acak
        horizontal_flip=True,    # Flip horizontal acak
        validation_split=0.2     # Gunakan 20% data untuk validasi
    )

    print("Memuat data training...")
    train_generator = datagen.flow_from_directory(
        DATASET_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='training'
    )

    print("Memuat data validasi...")
    validation_generator = datagen.flow_from_directory(
        DATASET_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation'
    )
    
    # Validasi apakah ada gambar di dalam folder
    if train_generator.samples == 0:
        print("ERROR: Tidak ada gambar ditemukan di dalam folder dataset.")
        return

    num_classes = len(train_generator.class_indices)
    print(f"\nDitemukan {num_classes} kelas: {train_generator.class_indices}")
    
    print("\nMembangun arsitektur model ResNet50V2...")
    model = create_model(num_classes)
    
    print("\nMemulai proses training model...")
    # Menjalankan proses training (loss & accuracy per epoch)
    model.fit(
        train_generator,
        epochs=EPOCHS,
        validation_data=validation_generator
    )
    
    print("\nTraining selesai! Menyimpan model...")
    model.save(MODEL_SAVE_PATH)
    print(f"Model berhasil disimpan di: {MODEL_SAVE_PATH}")
    print("Sekarang Anda dapat menjalankan aplikasi web (app.py)!")

if __name__ == "__main__":
    train()
