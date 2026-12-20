import os
import re

base_dir = r"f:\Physics Practice Material"
ocr_dir = os.path.join(base_dir, "scratch", "ocr_results")

txt_files = sorted([f for f in os.listdir(ocr_dir) if f.endswith(".txt")])

for f in txt_files:
    if "atomic_physics" in f or "nuclear_physics" in f:
        continue
    path = os.path.join(ocr_dir, f)
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
        
    print(f"=== {f} ===")
    # Find any page containing "Answer Keys" or "Key" or "Answer"
    pages = content.split("=== PAGE ")
    found = False
    for idx, page in enumerate(pages):
        if "answer key" in page.lower() or "keys" in page.lower():
            print(f"  Page {idx}: contains 'answer key' / 'keys' string.")
            found = True
            
    # Also let's print the last page's first 10 lines
    if len(pages) > 1:
        last_page_lines = [l.strip() for l in pages[-1].split("\n") if l.strip()]
        print(f"  Last Page ({len(pages)}): first 5 lines: {last_page_lines[:5]}")
        if len(pages) > 2:
            prev_page_lines = [l.strip() for l in pages[-2].split("\n") if l.strip()]
            print(f"  Page {len(pages)-1}: first 5 lines: {prev_page_lines[:5]}")
    print()
