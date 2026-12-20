import os

def print_page_content(txt_path, page_num, out_f):
    out_f.write(f"=== {os.path.basename(txt_path)} - PAGE {page_num} ===\n")
    with open(txt_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    parts = content.split(f"=== PAGE {page_num} ===")
    if len(parts) > 1:
        page_content = parts[1].split("=== PAGE")[0].strip()
        out_f.write(page_content + "\n")
    else:
        out_f.write("Page not found\n")
    out_f.write("\n")

dir_path = r"f:\Physics Practice Material\scratch\ocr_results"
out_path = r"f:\Physics Practice Material\scratch\print_pages_output.txt"
with open(out_path, "w", encoding="utf-8") as out_f:
    print_page_content(os.path.join(dir_path, "atomic_physics_01.txt"), 1, out_f)
    print_page_content(os.path.join(dir_path, "atomic_physics_02.txt"), 1, out_f)
    print_page_content(os.path.join(dir_path, "atomic_physics_02.txt"), 2, out_f)
    print_page_content(os.path.join(dir_path, "nuclear_physics_03.txt"), 1, out_f)
print("Saved to", out_path)
