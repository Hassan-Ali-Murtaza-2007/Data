import os
from PIL import Image

base_dir = r"f:\Physics Practice Material"
img_dir = os.path.join(base_dir, "scratch", "images")
assets_dir = os.path.join(base_dir, "assets")
os.makedirs(assets_dir, exist_ok=True)

crops = [
    # (source_img, target_name, box: (left, top, right, bottom))
    ("atomic_physics_01_page6.png", "atomic_physics_01_q61.png", (400, 100, 750, 240)),
    ("atomic_physics_02_page4.png", "atomic_physics_02_q44.png", (350, 380, 650, 480)),
    ("atomic_physics_02_page6.png", "atomic_physics_02_q64.png", (280, 250, 600, 390)),
    ("atomic_physics_02_page6.png", "atomic_physics_02_q66.png", (250, 580, 650, 780)),
    ("atomic_physics_02_page7.png", "atomic_physics_02_q71.png", (280, 550, 600, 700)),
    ("nuclear_physics_02_page5.png", "nuclear_physics_02_q47.png", (520, 120, 770, 340)),
    ("nuclear_physics_02_page6.png", "nuclear_physics_02_q56.png", (200, 200, 650, 300)),
    ("nuclear_physics_04_page2.png", "nuclear_physics_04_q15.png", (100, 250, 850, 440)),
]

for src, tgt, box in crops:
    src_path = os.path.join(img_dir, src)
    tgt_path = os.path.join(assets_dir, tgt)
    if os.path.exists(src_path):
        img = Image.open(src_path)
        cropped = img.crop(box)
        cropped.save(tgt_path)
        print(f"Cropped {src} -> {tgt} (size: {cropped.size})")
    else:
        print(f"Source not found: {src_path}")
