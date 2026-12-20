import fitz
import os

pdfs = [
    r"6. Atomic Physics\Atomic Physics 01.pdf",
    r"6. Atomic Physics\Atomic Physics 02.pdf",
    r"6. Atomic Physics\Atomic Physics 03.pdf",
    r"7. Nuclear Physics\Nuclear Physics 01.pdf",
    r"7. Nuclear Physics\Nuclear Physics 02.pdf",
    r"7. Nuclear Physics\Nuclear Physics 03.pdf",
    r"7. Nuclear Physics\Nuclear Physics 04.pdf",
]

base_dir = r"f:\Physics Practice Material"

for pdf in pdfs:
    path = os.path.join(base_dir, pdf)
    try:
        doc = fitz.open(path)
        img_count = 0
        draw_count = 0
        for page_num, page in enumerate(doc):
            images = page.get_images()
            img_count += len(images)
            drawings = page.get_drawings()
            draw_count += len(drawings)
        print(f"{pdf}: {img_count} image objects, {draw_count} drawing paths")
    except Exception as e:
        print(f"Error {pdf}: {e}")
