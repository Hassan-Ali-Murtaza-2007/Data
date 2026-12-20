import fitz  # PyMuPDF
from rapidocr_onnxruntime import RapidOCR
import os
import sys

def ocr_pdf(pdf_path, txt_path):
    print(f"Processing {pdf_path} -> {txt_path}...")
    if os.path.exists(txt_path):
        print("  Already processed. Skipping.")
        return
    
    doc = fitz.open(pdf_path)
    engine = RapidOCR()
    
    with open(txt_path, "w", encoding="utf-8") as f:
        for page_num in range(len(doc)):
            print(f"  Page {page_num+1}/{len(doc)}")
            page = doc[page_num]
            pix = page.get_pixmap(dpi=150)
            # convert to bytes
            img_bytes = pix.tobytes("png")
            # run OCR
            result, _ = engine(img_bytes)
            
            f.write(f"=== PAGE {page_num+1} ===\n")
            if result:
                for line in result:
                    text = line[1]
                    f.write(f"{text}\n")
            else:
                f.write("[No text detected]\n")
            f.write("\n")
    print(f"Finished {pdf_path}")

os.makedirs(r"f:\Physics Practice Material\scratch\ocr_results", exist_ok=True)

# Process Atomic Physics
ocr_pdf(r"f:\Physics Practice Material\6. Atomic Physics\Atomic Physics 01.pdf", 
        r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_01.txt")
ocr_pdf(r"f:\Physics Practice Material\6. Atomic Physics\Atomic Physics 02.pdf", 
        r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_02.txt")
ocr_pdf(r"f:\Physics Practice Material\6. Atomic Physics\Atomic Physics 03.pdf", 
        r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_03.txt")

print("All done!")
