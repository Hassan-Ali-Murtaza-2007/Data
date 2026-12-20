import os
import fitz # PyMuPDF

base_dir = r"f:\Physics Practice Material"
subdirs = [d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d)) and d[0].isdigit()]
# Sort by chapter number
subdirs.sort(key=lambda x: int(x.split(".")[0]))

remaining_dirs = [d for d in subdirs if int(d.split(".")[0]) >= 8]

total_pages = 0
pdf_list = []

for d in remaining_dirs:
    dir_path = os.path.join(base_dir, d)
    files = [f for f in os.listdir(dir_path) if f.lower().endswith(".pdf")]
    for f in sorted(files):
        pdf_path = os.path.join(dir_path, f)
        doc = fitz.open(pdf_path)
        pages_count = len(doc)
        total_pages += pages_count
        pdf_list.append((d, f, pages_count))
        doc.close()

print(f"Total PDFs: {len(pdf_list)}")
print(f"Total Pages: {total_pages}")
print("\nPDF breakdown:")
for d, f, c in pdf_list:
    print(f"  {d}/{f}: {c} pages")
