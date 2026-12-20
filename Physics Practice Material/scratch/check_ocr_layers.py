import fitz  # PyMuPDF
import sys
import os

def check_all_pdfs(folder):
    for root, dirs, files in os.walk(folder):
        for file in files:
            if file.endswith('.pdf') and not file.startswith('Online-Book'):
                path = os.path.join(root, file)
                try:
                    doc = fitz.open(path)
                    total_text_len = 0
                    has_real_text = False
                    for i, page in enumerate(doc):
                        text = page.get_text()
                        cleaned = text.replace("CamScanner", "").strip()
                        if len(cleaned) > 20:
                            has_real_text = True
                            total_text_len += len(cleaned)
                    if has_real_text:
                        print(f"[TEXT FOUND] {path}: total text length {total_text_len}")
                    else:
                        print(f"[IMAGE ONLY] {path}")
                except Exception as e:
                    print(f"Error {path}: {e}")

check_all_pdfs(r"f:\Physics Practice Material")
