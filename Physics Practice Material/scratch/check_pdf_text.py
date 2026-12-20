import fitz  # PyMuPDF
import sys

def check_pdf(path):
    print(f"Checking {path}...")
    try:
        doc = fitz.open(path)
        print(f"  Pages: {len(doc)}")
        for page_num in range(min(5, len(doc))):
            page = doc[page_num]
            text = page.get_text()
            print(f"  Page {page_num+1} text length: {len(text.strip())}")
            if text.strip():
                print(f"  Sample text:\n{text.strip()[:300]}\n")
            else:
                print("  No text extracted (might be scanned/image-only)")
    except Exception as e:
        print(f"  Error: {e}")

check_pdf(r"f:\Physics Practice Material\6. Atomic Physics\Atomic Physics 01.pdf")
check_pdf(r"f:\Physics Practice Material\7. Nuclear Physics\Nuclear Physics 01.pdf")
check_pdf(r"f:\Physics Practice Material\8. AC Circuits\AC Circuits 01.pdf")
