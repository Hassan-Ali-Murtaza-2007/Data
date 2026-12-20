import fitz  # PyMuPDF
import os

pdf_path = r"f:\Physics Practice Material\6. Atomic Physics\Atomic Physics 01.pdf"
output_dir = r"f:\Physics Practice Material\scratch"
os.makedirs(output_dir, exist_ok=True)

doc = fitz.open(pdf_path)
page = doc[0]
pix = page.get_pixmap(dpi=150)
output_path = os.path.join(output_dir, "atomic_physics_01_page1.png")
pix.save(output_path)
print(f"Saved to {output_path}")
