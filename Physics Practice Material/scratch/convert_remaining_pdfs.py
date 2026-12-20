import os
import fitz # PyMuPDF

base_dir = r"f:\Physics Practice Material"
img_dir = os.path.join(base_dir, "scratch", "images")
os.makedirs(img_dir, exist_ok=True)

subdirs = [d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d)) and d[0].isdigit()]
subdirs.sort(key=lambda x: int(x.split(".")[0]))

remaining_dirs = [d for d in subdirs if int(d.split(".")[0]) >= 8]

print("Starting PDF to image conversion...")

for d in remaining_dirs:
    dir_path = os.path.join(base_dir, d)
    files = [f for f in os.listdir(dir_path) if f.lower().endswith(".pdf")]
    for f in sorted(files):
        pdf_path = os.path.join(dir_path, f)
        # Target prefix, e.g., ac_circuits_01
        ch_num = d.split(".")[0].strip()
        sheet_num = f.split(".pdf")[0][-2:].strip()
        prefix = f.lower().replace(" & ", "_").replace(" (kinematics)", "").replace(", ", "_").replace(" ", "_").replace(".pdf", "")
        # Normalize double underscores or trailing numbers
        # e.g., ac_circuits_01
        
        print(f"Converting {f}...")
        doc = fitz.open(pdf_path)
        for page_num in range(len(doc)):
            page = doc[page_num]
            pix = page.get_pixmap(dpi=150)
            out_name = f"{prefix}_page{page_num + 1}.png"
            out_path = os.path.join(img_dir, out_name)
            pix.save(out_path)
        doc.close()

print("PDF page conversion completed successfully!")
