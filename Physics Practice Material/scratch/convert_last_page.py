import fitz

pdf_path = r"f:\Physics Practice Material\6. Atomic Physics\Atomic Physics 01.pdf"
doc = fitz.open(pdf_path)
page = doc[7]  # page 8 (0-indexed 7)
pix = page.get_pixmap(dpi=150)
output_path = r"f:\Physics Practice Material\scratch\atomic_physics_01_page8.png"
pix.save(output_path)
print("Saved to", output_path)
