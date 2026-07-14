import os
import random
from PIL import Image, ImageDraw

TARGET_CLASSES = [
    "Ginjal", "Hati", "Hidung", "Jantung", "Kulit", 
    "Lambung", "Mata", "Otak", "Paru-paru", "Usus"
]
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")

if not os.path.exists(DATASET_DIR):
    os.makedirs(DATASET_DIR)

print("Mulai membuat mock dataset untuk simulasi training lokal...")
for organ in TARGET_CLASSES:
    organ_dir = os.path.join(DATASET_DIR, organ)
    if not os.path.exists(organ_dir):
        os.makedirs(organ_dir)
    
    # Generate 15 gambar per organ
    for i in range(15):
        # Buat gambar dengan warna background acak
        color = (random.randint(50, 200), random.randint(50, 200), random.randint(50, 200))
        img = Image.new('RGB', (224, 224), color=color)
        d = ImageDraw.Draw(img)
        # Tulis nama organ di tengah
        d.text((60, 100), f"{organ} {i}", fill=(255, 255, 255))
        
        img.save(os.path.join(organ_dir, f"{organ}_{i}.jpg"))

print(f"✅ Mock dataset berhasil dibuat di: {DATASET_DIR}")
