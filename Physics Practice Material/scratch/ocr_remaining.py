import os
from rapidocr_onnxruntime import RapidOCR

base_dir = r"f:\Physics Practice Material"
img_dir = os.path.join(base_dir, "scratch", "images")
ocr_out_dir = os.path.join(base_dir, "scratch", "ocr_results")
os.makedirs(ocr_out_dir, exist_ok=True)

# List all PNG images in scratch/images
all_images = sorted([f for f in os.listdir(img_dir) if f.endswith(".png")])

# Group images by prefix (e.g. ac_circuits_01)
groups = {}
for f in all_images:
    prefix = f.split("_page")[0]
    # We only care about remaining chapters (not atomic_physics or nuclear_physics)
    if "atomic_physics" not in prefix and "nuclear_physics" not in prefix:
        groups.setdefault(prefix, []).append(f)

# Sort the images inside each group by page number
for prefix in groups:
    groups[prefix].sort(key=lambda x: int(x.split("_page")[1].split(".png")[0]))

engine = RapidOCR()

print(f"Starting OCR for {len(groups)} remaining sheets (total pages: {sum(len(v) for v in groups.values())})...")

for prefix, imgs in sorted(groups.items()):
    out_path = os.path.join(ocr_out_dir, f"{prefix}.txt")
    if os.path.exists(out_path):
        print(f"Skipping {prefix} (already OCRed)")
        continue
        
    print(f"Processing {prefix} ({len(imgs)} pages)...")
    with open(out_path, "w", encoding="utf-8") as out:
        for idx, img_name in enumerate(imgs):
            page_num = idx + 1
            img_path = os.path.join(img_dir, img_name)
            out.write(f"=== PAGE {page_num} ===\n")
            
            result, _ = engine(img_path)
            if result:
                for line in result:
                    text = line[1]
                    out.write(text + "\n")
            out.write("\n")
            
print("OCR extraction completed successfully for all remaining chapters!")
