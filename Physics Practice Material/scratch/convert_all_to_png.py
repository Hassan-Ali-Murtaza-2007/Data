import fitz
import os

base_dir = r"f:\Physics Practice Material"
output_dir = os.path.join(base_dir, "scratch", "images")
os.makedirs(output_dir, exist_ok=True)

pdfs = {
    "atomic_physics_01": r"6. Atomic Physics\Atomic Physics 01.pdf",
    "atomic_physics_02": r"6. Atomic Physics\Atomic Physics 02.pdf",
    "atomic_physics_03": r"6. Atomic Physics\Atomic Physics 03.pdf",
    "nuclear_physics_01": r"7. Nuclear Physics\Nuclear Physics 01.pdf",
    "nuclear_physics_02": r"7. Nuclear Physics\Nuclear Physics 02.pdf",
    "nuclear_physics_03": r"7. Nuclear Physics\Nuclear Physics 03.pdf",
    "nuclear_physics_04": r"7. Nuclear Physics\Nuclear Physics 04.pdf",
}

for name, rel_path in pdfs.items():
    path = os.path.join(base_dir, rel_path)
    print(f"Converting {name}...")
    try:
        doc = fitz.open(path)
        for page_num in range(len(doc)):
            page = doc[page_num]
            pix = page.get_pixmap(dpi=150)
            out_name = f"{name}_page{page_num+1}.png"
            out_path = os.path.join(output_dir, out_name)
            pix.save(out_path)
        print(f"  Done. Converted {len(doc)} pages.")
    except Exception as e:
        print(f"  Error: {e}")
print("All PDFs converted to images!")
